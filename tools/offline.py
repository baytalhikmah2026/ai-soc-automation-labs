"""The emergency suitcase: what do we need to build the house again without the internet?

Usage: uv run python tools/offline.py list             look at every image, write offline/manifest.json
       uv run python tools/offline.py pack mailpit …   pack the images of these services into offline/
       uv run python tools/offline.py check            is every packed archive still the one we packed?
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

FOLDER = Path("offline")
LIST = FOLDER / "manifest.json"
# Not images, and just as missing on the day without internet
MORE = [
    {"what": "the project with its history", "how": "git bundle create offline/project.bundle --all"},
    {"what": "the instruments of Cortex", "how": "docker image save -o offline/instruments.tar "
     "$(jq -r '.dockerImage // empty' cortex/*/*/*.json | sort -u)"},
    {"what": "the two scanners, gitleaks and Syft", "how": "docker image save -o offline/scanners.tar "
     "zricethezav/gitleaks:v8.30.1 anchore/syft:v1.58.0"},
    {"what": "Python itself", "how": "the Pythons of uv, folder: uv python dir"},
    {"what": "the Python packages", "how": "the cache of uv, folder: uv cache dir"},
    {"what": "the checks before each commit", "how": "the cache of pre-commit, folder: ~/.cache/pre-commit"},
    {"what": "the AI model", "how": "volume lq-ollama-data, packed like a backup"},
]
NEVER = [".env", "compose/*/private/", "licence keys"]


def docker(*words: str) -> str:
    return subprocess.run(["docker", *words], check=True, capture_output=True, text=True).stdout


def fingerprint(path: Path) -> str:
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def services() -> dict[str, str]:
    """Every service and its image. --no-interpolate: passwords have no business in here."""
    house = json.loads(docker("compose", "--profile", "*", "config", "--format", "json", "--no-interpolate"))
    images = docker("compose", "--profile", "*", "config", "--images").split()
    names = {}
    for name, one in house["services"].items():
        start = one["image"].split("${")[0]    # the part in front of the version
        names[name] = next(image for image in sorted(images) if image.startswith(start))
    return names


def look(image: str) -> dict:
    """Size and fingerprint. Our own images were never in a shop, so they only have their own number."""
    found = json.loads(docker("image", "inspect", image))[0]
    shop = found.get("RepoDigests") or []
    ours = image.startswith("lindqvist-")
    return {"image": image, "megabytes": round(found["Size"] / 1e6),
            "digest": found["Id"] if ours or not shop else shop[0].split("@")[1]}


def read() -> dict:
    return json.loads(LIST.read_text(encoding="utf-8")) if LIST.exists() else {"packed": {}}


def write(manifest: dict) -> None:
    LIST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")


def check(manifest: dict) -> list[str]:
    found = []
    for name, sha256 in manifest["packed"].items():
        archive = FOLDER / name
        if not archive.exists():
            found.append(f"{name}: not in the suitcase")
        elif fingerprint(archive) != sha256:
            found.append(f"{name}: not the archive that we packed")
    return found


def main(job: str, *wanted: str) -> int:
    FOLDER.mkdir(exist_ok=True)
    manifest = read()
    if job == "list":
        images = [look(image) for image in sorted(set(services().values()))]
        write({"images": images, "more": MORE, "never": NEVER, "packed": manifest["packed"]})
        print(f"{len(images)} images, {sum(one['megabytes'] for one in images) / 1000:.1f} GB on disk")
    elif job == "pack":
        for service in wanted:
            archive = FOLDER / f"{service}.tar"
            docker("image", "save", "-o", str(archive), services()[service])
            manifest["packed"][archive.name] = fingerprint(archive)
            print(f"{archive}: {archive.stat().st_size / 1e6:.0f} MB")
        write(manifest)
    elif job == "check":
        found = check(manifest)
        print(*found or [f"{len(manifest['packed'])} packed, and every one is as it was."], sep="\n")
        return 1 if found else 0
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(*(sys.argv[1:] or ["help"])))

"""Three places, one recipe? Compares each n8n workflow in Git with the one that's saved and the one that's running.

    uv run python tools/workflows.py                    compare all of them
    uv run python tools/workflows.py restore lq-book    put the version from Git back into n8n, and switch it on
"""

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

FOLDER = Path("workflows/n8n")
# Where a box stands on the canvas, and two notes that n8n adds on its own
NOISE = {"position", "webhookId", "binaryMode"}


def n8n(*words: str, stdin: str | None = None) -> str:
    done = subprocess.run(["docker", "compose", "exec", "-T", "n8n", *words],
                          input=stdin, capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise SystemExit(f"n8n couldn't do it: {done.stderr.strip() or done.stdout.strip()}")
    return done.stdout


def export(which: str) -> dict[str, dict]:
    file = f"/tmp/{which}.json"
    n8n("n8n", "export:workflow", "--all", *(["--published"] if which == "running" else []), f"--output={file}")
    found = json.loads(n8n("cat", file))
    return {workflow["name"]: workflow for workflow in found if not workflow.get("isArchived")}


def in_git() -> dict[str, dict]:
    return {path.stem: json.loads(path.read_text(encoding="utf-8")) for path in sorted(FOLDER.glob("*.json"))}


def parts(workflow: dict) -> dict[str, object]:
    """Everything that decides what a workflow does. Notes that n8n writes for itself don't matter."""
    boxes = {f"box {node['name']}": {key: value for key, value in node.items() if key not in NOISE}
             for node in workflow["nodes"]}
    arrows = {f"arrows from {name}": goes_to for name, goes_to in workflow["connections"].items()}
    settings = {key: value for key, value in workflow["settings"].items() if key not in NOISE}
    return boxes | arrows | {"settings": settings}


def differences(one: dict, other: dict) -> list[str]:
    left, right = parts(one), parts(other)
    return sorted(name for name in left.keys() | right.keys() if left.get(name) != right.get(name))


def report(git: dict, saved: dict, running: dict) -> list[str]:
    """One line for each workflow that isn't the same everywhere, with what to do about it."""
    lines = []
    for name in sorted(git.keys() | saved.keys()):
        if name not in saved:
            lines.append(f"{name}: in Git, but not in n8n. Restore it")
        elif name not in git:
            lines.append(f"{name}: in n8n, but not in Git. Save it, or delete it")
        else:
            if changed := differences(git[name], saved[name]):
                lines.append(f"{name}: changed in n8n, but not in Git ({', '.join(changed)})")
            if name in running and (waiting := differences(saved[name], running[name])):
                lines.append(f"{name}: saved in n8n, but not published ({', '.join(waiting)})")
            if name not in running and any(node["type"].endswith(("webhook", "formTrigger", "scheduleTrigger", "executeWorkflowTrigger"))
                                           for node in git[name]["nodes"]):
                lines.append(f"{name}: switched off, so nothing can start it")
    return lines


def restore(name: str) -> None:
    workflow = in_git()[name]
    n8n("sh", "-c", "cat > /tmp/import.json", stdin=json.dumps([workflow]))
    n8n("n8n", "import:workflow", "--input=/tmp/import.json")
    n8n("n8n", "publish:workflow", f"--id={workflow['id']}")
    print(f"{name} is back, as it is in Git. n8n switches it on within a minute.")


def main() -> None:
    if sys.argv[1:2] == ["restore"] and len(sys.argv) == 3:
        restore(sys.argv[2])
        return
    git = in_git()
    with ThreadPoolExecutor() as both:
        saved, running = both.map(export, ("saved", "running"))
    lines = report(git, saved, running)
    print("\n".join(lines) or f"{len(git)} workflows, and all three places tell the same story.")
    raise SystemExit(1 if lines else 0)


if __name__ == "__main__":
    main()

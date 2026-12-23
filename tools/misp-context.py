"""Connects an event with the techniques from ATT&CK, as written down in a file.

    uv run python tools/misp-context.py cti/context/payoutphish.json

First it looks up every number in our own ATT&CK list. If one is wrong, nothing is connected at all.
"""

import json
import sys
from pathlib import Path

from mispapi import misp

GALAXY = "mitre-attack-pattern"


def wrong(techniques: list[dict], attack: dict) -> list[str]:
    found = []
    for number in (technique["id"] for technique in techniques):
        entry = attack.get(number)
        if entry is None:
            found.append(f"{number} doesn't exist in ATT&CK 20.1")
        elif "replaced_by" in entry:
            found.append(f"{number} was withdrawn, use {entry['replaced_by'] or 'another one'}")
    return found


def cluster(galaxy_id: str, number: str) -> dict:
    """MISP's search looks into every text. We only take the one whose name ends with our number."""
    hits = misp("tomas", "POST", f"galaxy_clusters/index/{galaxy_id}", {"context": "all", "searchall": number})
    return next(hit["GalaxyCluster"] for hit in hits if hit["GalaxyCluster"]["value"].endswith(f" - {number}"))


def main():
    plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    attack = json.loads(Path("detections/attack-v20.1.json").read_text(encoding="utf-8"))["techniques"]
    if found := wrong(plan["techniques"], attack):
        raise SystemExit("Nothing connected.\n" + "\n".join(f"  ! {line}" for line in found))

    galaxy = next(g["Galaxy"]["id"] for g in misp("tomas", "GET", "galaxies/index") if g["Galaxy"]["type"] == GALAXY)
    event = misp("tomas", "GET", f"events/view/{plan['event']}")["Event"]
    lines = {a["uuid"]: a for a in event["Attribute"]}

    for technique in plan["techniques"]:
        whole = technique["on"] == "event"
        target, place = (event, "event") if whole else (lines[technique["on"]], "attribute")
        hit = cluster(galaxy, technique["id"])
        name = f"{hit['value']:<30} on {'the whole event' if whole else target['value']}"
        if hit["tag_name"] in [tag["name"] for tag in target.get("Tag", [])]:
            print(f"already there: {name}")
            continue
        misp("tomas", "POST", f"galaxies/attachCluster/{target['id']}/{place}/local:0", {"Galaxy": {"target_id": hit["id"]}})
        print(f"connected:     {name}")

    print("still open:")
    for question in plan["open"]:
        print(f"  ? {question}")


if __name__ == "__main__":
    main()

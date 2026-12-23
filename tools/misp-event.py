"""Pins an event from cti/events/ to the noticeboard, in Tomas's name.

    uv run python tools/misp-event.py cti/events/payoutphish.json

Run it again after a change in the file: what's already there stays, and what's new is added.
"""

import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

from mispapi import MispSaysNo, misp

NOW = datetime.now().astimezone().replace(microsecond=0)


def ready(attribute):
    """In the file, 'today' means: seen again just now. 'today-30' means: last seen 30 days ago."""
    word, _, days = attribute.get("last_seen", "").partition("-")
    if word == "today":
        attribute["last_seen"] = (NOW - timedelta(days=int(days or 0))).isoformat()
    return {"distribution": "5", **attribute}    # 5 = travels exactly as far as its event


def main():
    plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    attributes, objects = plan.pop("Attribute", []), plan.pop("Object", [])

    try:
        event = misp("tomas", "GET", f"events/view/{plan['uuid']}")["Event"]
        print(f"event {event['id']}: already there")
    except MispSaysNo:
        event = misp("tomas", "POST", "events/add", plan)["Event"]
        print(f"event {event['id']}: created")

    there = {a["uuid"] for a in event.get("Attribute", [])} | {o["uuid"] for o in event.get("Object", [])}

    for attribute in attributes:
        if attribute["uuid"] not in there:
            misp("tomas", "POST", f"attributes/add/{event['id']}", ready(attribute))
            print(f"  + {attribute['type']:<10} {attribute['value']}")

    for thing in objects:
        if thing["uuid"] in there:
            continue
        name = thing.pop("template")
        template = next(
            t["ObjectTemplate"] for t in misp("tomas", "GET", "objectTemplates/index") if t["ObjectTemplate"]["name"] == name
        )
        thing["Attribute"] = [ready(a) for a in thing["Attribute"]]
        misp("tomas", "POST", f"objects/add/{event['id']}/{template['id']}", {"distribution": "5", **thing})
        print(f"  + object {name}: " + ", ".join(a["object_relation"] for a in thing["Attribute"]))


if __name__ == "__main__":
    main()

"""Do the label and the reach of an event agree?

    uv run python tools/labelcheck.py EVENT        (its number or its uuid)

It only reads. Exit code 0 means: everything fits.
"""

import json
import sys
from pathlib import Path

REACH = {"0": "only us", "1": "everybody on this server", "2": "connected servers", "3": "everybody", "4": "the sharing group"}


def names(thing: dict) -> list[str]:
    return [tag["name"] for tag in thing.get("Tag", [])]


def problems(event: dict, labels: dict) -> list[str]:
    found = []
    for kind, words in (("TLP", labels["tlp"]), ("PAP", labels["pap"])):
        have = [name for name in names(event) if name.lower().startswith(kind.lower() + ":")]
        if len(have) != 1:
            found.append(f"{kind}: needs exactly one label, has {len(have)}")
        for name in have:
            if name not in words:
                found.append(f"{kind}: {name} isn't one of our labels")
    for name in names(event):
        allowed = labels["tlp"].get(name, {}).get("distribution")
        if allowed and event["distribution"] not in allowed:
            found.append(f"{name} doesn't fit the reach: this event goes to {REACH[event['distribution']]}")
    return found


def main():
    from mispapi import misp

    event = misp("maja", "GET", f"events/view/{sys.argv[1]}")["Event"]
    found = problems(event, json.loads(Path("cti/labels.json").read_text(encoding="utf-8")))
    print(f"{event['info']}\n  labels: {', '.join(names(event)) or 'none'}\n  reach:  {REACH[event['distribution']]}")
    for problem in found:
        print(f"  ! {problem}")
    if not found:
        print("  label and reach agree")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

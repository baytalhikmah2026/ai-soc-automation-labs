"""What does a note tell a partner about us, without meaning to?

Usage: uv run python tools/shareable.py look EVENT [--as nordvik]     read it the way a partner reads it
       uv run python tools/shareable.py tidy EVENT                    take out case numbers and exact times
       uv run python tools/shareable.py say NOTE "a better comment"   NOTE is the number that `look` shows
       uv run python tools/shareable.py title EVENT "a better title"
"""

import argparse
import json
import re
from collections.abc import Iterator
from pathlib import Path

from mispapi import MispSaysNo, misp
from redact import PATTERNS

PARTNERS = [one["name"].split()[0] for one in json.loads(Path("cti/people.json").read_text(encoding="utf-8"))["organisations"]]
CASE = r"(?i)(?:candidate from )?\bcase #?\d+:? ?"
TELLS = {
    "a case number": CASE,
    "a member's number": f"{PATTERNS['MEMBER']}|{PATTERNS['PENSION']}",
    "one of our accounts": PATTERNS["SERVICE"],
    "a colleague": PATTERNS["STAFF"],
    "one of our machines": PATTERNS["HOST"],
    "what happened to us": r"(?i)\b(?:on|from|in|into|at|to) our\b|\ba member\b",
    "who told us": r"\b(?:" + "|".join(PARTNERS) + r")\b",
}


def notes(event: dict) -> Iterator[dict]:
    """Every single finding, also the ones inside an object."""
    yield from event.get("Attribute", [])
    for thing in event.get("Object", []):
        yield from thing["Attribute"]


def told(text: str) -> list[str]:
    return [what for what, pattern in TELLS.items() if re.search(pattern, text or "")]


def day(moment: str) -> str:
    """The day is enough. The minute says when somebody was sitting at our desk."""
    return moment[:10] + "T00:00:00+00:00"


def problems(event: dict) -> list[str]:
    found = [f"title: {what}" for what in told(event["info"])]
    for note in notes(event):
        name = f"note {note['id']} ({note['type']})"
        found += [f"{name}: {what}, in \"{note['comment']}\"" for what in told(note.get("comment", ""))]
        found += [f"{name}: the exact time, in {field}" for field in ("first_seen", "last_seen")
                  if note.get(field) and "T00:00:00" not in note[field]]
    for thing in event.get("Object", []):
        found += [f"object {thing['name']}: {what}" for what in told(thing.get("comment", ""))]
    for report in event.get("EventReport", []):    # a bulletin may greet its reader by name
        found += [f"bulletin {report['id']} ({report['name']}): {what}" for what in told(report["content"]) if what != "who told us"]
    return found


def tidy(event: dict) -> None:
    title = re.sub(CASE, "", event["info"])
    if title != event["info"]:
        misp("tomas", "POST", f"events/edit/{event['id']}", {"info": title})
        print(f"title: {title}")
    for note in notes(event):
        change = {field: day(note[field]) for field in ("first_seen", "last_seen")
                  if note.get(field) and "T00:00:00" not in note[field]}
        if change:
            misp("tomas", "POST", f"attributes/edit/{note['id']}", change)
            print(f"note {note['id']}: only the day")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("job", choices=["look", "tidy", "say", "title"])
    parser.add_argument("number")
    parser.add_argument("words", nargs="?")
    parser.add_argument("--as", dest="who", default="maja", choices=["maja", "nordvik", "aurora"])
    asked = parser.parse_args()
    if asked.job in ("say", "title"):
        if not asked.words or told(asked.words):
            raise SystemExit(f"Not yet: {', '.join(told(asked.words)) or 'there are no words'}")
        place, field = ("attributes", "comment") if asked.job == "say" else ("events", "info")
        misp("tomas", "POST", f"{place}/edit/{asked.number}", {field: asked.words})
        return print(f"{asked.job} {asked.number}: {asked.words}")
    try:
        event = misp(asked.who, "GET", f"events/view/{asked.number}")["Event"]
    except MispSaysNo:
        raise SystemExit(f"{asked.who} can't see this note at all.") from None
    if asked.job == "tidy":
        return tidy(event)
    found = problems(event)
    print(event["info"], *(f"  ! {line}" for line in found), sep="\n")
    if found:
        raise SystemExit(1)
    print("  nothing in it is about us")


if __name__ == "__main__":
    main()

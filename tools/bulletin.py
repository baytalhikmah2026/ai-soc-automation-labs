"""Writes a bulletin for a partner, from what this partner can see on the noticeboard anyway.

    uv run python tools/bulletin.py nordvik --out cti/bulletins/december.md
    uv run python tools/bulletin.py nordvik --out cti/bulletins/december.md --pin EVENT

With --pin, Tomas also hangs it on the note EVENT. After that, Maja has to release the note again.
"""

import argparse
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

from ageing import POLICY, scored
from casereport import NUMBERS

LABELS = json.loads(Path("cti/labels.json").read_text(encoding="utf-8"))
MEANS = {
    "tlp": {"tlp:amber+strict": "only for colleagues in your own organisation who need it",
            "tlp:amber": "for your organisation, and for customers who need it to protect themselves",
            "tlp:green": "for the whole community, but not for the public",
            "tlp:clear": "for everybody"},
    "pap": {"PAP:RED": "look into your own logs, quietly",
            "PAP:AMBER": "search and ask, but do nothing that the attacker could notice",
            "PAP:GREEN": "you may block it",
            "PAP:CLEAR": "anything the law allows"},
}


def strictest(kind: str, names: set[str]) -> str:
    known = [name for name in names if name in LABELS[kind]]
    if not known:
        raise SystemExit(f"A note has no {kind.upper()} label. Without one, nothing goes out.")
    return max(known, key=lambda name: LABELS[kind][name]["thehive"])


def harmless(value: str) -> str:
    """Nobody can click on it by accident any more."""
    return value.replace("http", "hxxp", 1).replace(".", "[.]").replace("@", "[@]")


def bulletin(partner: str, lines: list[dict], today: str) -> str:
    fresh = [line for line in lines if line["decay_score"][0]["score"] >= POLICY["threshold"]]
    if not fresh:
        raise SystemExit("There's nothing fresh for this partner. An empty bulletin helps nobody.")

    stories = defaultdict(list)
    for line in fresh:
        story = re.sub(r"^Candidate from case \d+: ", "", line["Event"]["info"])    # our case numbers help nobody outside
        stories[story].append(line)
    # First for each line on its own: a note without a label mustn't hide behind its neighbour's
    each = {strictest("tlp", {tag["name"] for tag in line["Tag"]}) for line in fresh}
    tlp = strictest("tlp", each)
    if tlp not in MEANS["tlp"]:
        raise SystemExit(f"{tlp} never goes into a letter.")
    corner = f"**{tlp.upper()}** ({MEANS['tlp'][tlp]})"

    text = [corner, "", "# Bulletin from the Lindqvist Pension Fund", "", f"For: {partner.capitalize()} · Date: {today}"]
    for story, its_lines in stories.items():
        pap = strictest("pap", {tag["name"] for line in its_lines for tag in line["Tag"]})
        text += ["", f"## {story}", "", f"**What you may do:** {MEANS['pap'][pap]} ({pap})", "",
                 "| Look for | Kind | Freshness |", "|---|---|---|"]
        for line in sorted(its_lines, key=lambda line: line["type"]):
            text.append(f"| `{harmless(line['value'])}` | {line['type']} | {line['decay_score'][0]['score']:.0f} of 100 |")
    text += ["", "Have you seen one of these? Please tell us, even if it turned out to be harmless.", "", corner, ""]

    if NUMBERS.search("\n".join(text)):
        raise SystemExit("There's a member's number in it. Nothing was written.")
    return "\n".join(text)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("partner", choices=["nordvik", "aurora"])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--pin", metavar="EVENT")
    args = parser.parse_args()

    # We ask with the partner's key: what they can't see can't get into the bulletin by mistake
    lines = scored(args.partner, {"to_ids": 1, "published": 1, "includeEventTags": 1})
    text = bulletin(args.partner, lines, date.today().isoformat())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8", newline="\n")
    print(f"written: {args.out}")

    if args.pin:
        from mispapi import misp

        event = misp("tomas", "GET", f"events/view/{args.pin}")["Event"]["id"]
        misp("tomas", "POST", f"eventReports/add/{event}", {"name": f"Bulletin {args.out.stem}", "content": text, "distribution": "5"})
        print(f"pinned to event {event}. Maja has to release it again")


if __name__ == "__main__":
    main()

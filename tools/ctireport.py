"""One page about the noticeboard: numbers only, so that everybody in the house may read it.

Usage: uv run tools/ctireport.py "Module 6" --out reports/06-shared-intelligence.md
"""

import argparse
import re
from collections import Counter
from pathlib import Path

from ageing import scored, state
from casereport import ask, case, fill
from mispapi import misp

RELEASED = 'workflow:state="release"'
ANSWERS = {"known": r"^Noticeboard: \d+ known", "nothing found": r"^Noticeboard: nothing", "no answer": r"^Noticeboard: no answer"}


def answers(notes: list[list[str]]) -> Counter:
    """What did the board say in each case? A case without a note had nothing to ask."""
    found = Counter()
    for messages in notes:
        kinds = [kind for kind, pattern in ANSWERS.items() if any(re.search(pattern, text) for text in messages)]
        found[kinds[0] if kinds else "nothing to ask"] += 1
    return found


def approvals(events: list[dict]) -> dict[str, int]:
    """Everything that left the house needs Maja's release. Without it, it's an action without an approval."""
    out = [event for event in events if event["published"] and str(event["distribution"]) != "0"]
    good = [event for event in out if RELEASED in [tag["Tag"]["name"] for tag in event.get("EventTag", [])]]
    return {"Human approvals": len(good), "Unapproved actions": len(out) - len(good)}


def report(board: Counter, fresh: Counter, readers: dict[str, int], numbers: dict[str, int]) -> str:
    lines = ["# Shared intelligence", "", "## What the board did for our cases", "", "| The board said | Cases |", "|---|---|"]
    lines += [f"| {word} | {board[word]} |" for word in [*ANSWERS, "nothing to ask"]]
    lines += ["", "## How fresh our knowledge is", "", "| State | Lines |", "|---|---|"]
    lines += [f"| {word} | {fresh[word]} |" for word in ("active", "review", "expired")]
    lines += ["", "## Who can read our released notes", "", "| Partner | Notes |", "|---|---|"]
    lines += [f"| {who} | {number} |" for who, number in readers.items()]
    lines += ["", "## In numbers", ""] + [f"- {name}: **{number}**" for name, number in numbers.items()]
    lines += ["", "No indicator is named on this page. The rules: `docs/cti-promotion.md` and `docs/cti-decay-policy.md`."]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("milestone", help='for example "Module 6"')
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    ours = ask({"_name": "listCase"}, {"_name": "filter", "_field": "_createdBy", "_value": "n8n@lindqvist.test"})
    board = answers([[note["message"] for note in case(c["number"], {"_name": "comments"})] for c in ours])
    lines = scored("maja", {"tags": [RELEASED], "to_ids": 1, "published": 1})
    fresh = Counter(state(line["decay_score"][0]["score"]) for line in lines)
    readers = {who.capitalize(): len(misp(who, "GET", "events/index")) for who in ("nordvik", "aurora")}
    numbers = approvals(misp("maja", "GET", "events/index"))

    args.out.write_text(report(board, fresh, readers, numbers), encoding="utf-8", newline="\n")
    fill(args.milestone, numbers)
    print(f"written: {args.out}")


if __name__ == "__main__":
    main()

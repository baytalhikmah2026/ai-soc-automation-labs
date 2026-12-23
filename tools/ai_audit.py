"""Reads the visitors' book of the AI, and asks the uncomfortable questions.

    uv run python tools/ai_audit.py            what's in the book?
    uv run python tools/ai_audit.py --cases    do the book and the notes in TheHive tell the same story?
    bash tools/ai.sh ai_audit.py --tidy        deletes lines that are older than the policy allows
"""

import argparse
import json
import re
from collections import Counter
from datetime import UTC, datetime, timedelta

from ai_log import BOOK
from redact import BOUNDARY

NOTE = re.compile(r"^AI draft, read and accepted by (\w+)\.")


def read() -> list[dict]:
    return [json.loads(line) for line in BOOK.read_text(encoding="utf-8").splitlines()] if BOOK.exists() else []


def summary(lines: list[dict]) -> dict:
    events = Counter(line["event"] for line in lines)
    return {
        "asked for a draft": events["drafted"] + events["refused"],
        "drafted": events["drafted"],
        "refused by our own program": events["refused"],
        "accepted by a person": events["approved"],
        "turned down by a person": events["rejected"],
        "nobody decided in time": events["expired"],
        "still in the tray": events["drafted"] - events["approved"] - events["rejected"] - events["expired"],
    }


def without_a_yes(notes: dict[int, list[str]], lines: list[dict]) -> list[str]:
    """Each accepted draft in a case needs its line in the book, with the same name on it."""
    yes = Counter((line["case"], line["reviewer"]) for line in lines if line["event"] == "approved")
    found = []
    for number, texts in notes.items():
        for text in texts:
            if hit := NOTE.match(text):
                who = (number, hit[1].lower())
                if yes[who] == 0:
                    found.append(f"case #{number}: a draft in the name of {hit[1]}, but no such line in the book")
                yes[who] -= 1
    return found


def without_a_note(notes: dict[int, list[str]], lines: list[dict]) -> list[str]:
    """And the other way round: a yes in the book, but no draft in the case."""
    signed = Counter((number, hit[1].lower()) for number, texts in notes.items() for text in texts if (hit := NOTE.match(text)))
    yes = Counter((line["case"], line["reviewer"]) for line in lines if line["event"] == "approved")
    return [f"case #{number}: a yes from {who.capitalize()} in the book, but no draft in the case"
            for number, who in (yes - signed) if number in notes]


def notes_in_cases() -> dict[int, list[str]]:
    from casereport import ask, case

    ours = ask({"_name": "listCase"}, {"_name": "filter", "_field": "_createdBy", "_value": "n8n@lindqvist.test"})
    return {c["number"]: [log["message"] for log in case(c["number"], {"_name": "tasks"}, {"_name": "logs"})] for c in ours}


def tidy(lines: list[dict], now: datetime) -> list[dict]:
    oldest = now - timedelta(days=30 * BOUNDARY["keep_log_months"])
    return [line for line in lines if datetime.fromisoformat(line["time"]) >= oldest]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cases", action="store_true")
    parser.add_argument("--tidy", action="store_true")
    args = parser.parse_args()
    lines = read()
    if args.tidy:
        keep = tidy(lines, datetime.now(UTC))
        BOOK.write_text("".join(json.dumps(line, ensure_ascii=False, sort_keys=True) + "\n" for line in keep),
                        encoding="utf-8", newline="\n")
        print(f"{len(lines) - len(keep)} old lines deleted, {len(keep)} kept")
    elif args.cases:
        notes = notes_in_cases()
        found = without_a_yes(notes, lines) + without_a_note(notes, lines)
        print("\n".join(found) or "Every draft in a case has its yes in the book.")
        raise SystemExit(1 if found else 0)
    else:
        for name, number in summary(lines).items():
            print(f"{name:<28} {number}")


if __name__ == "__main__":
    main()

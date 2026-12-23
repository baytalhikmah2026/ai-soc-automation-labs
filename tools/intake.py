"""The reception desk for tips from outside. Nothing gets past it unread, and nothing gets clicked by accident.

Usage: uv run python tools/intake.py take cti/samples/research-nordvik.txt --source nordvik --told-by "seen themselves"
       uv run python tools/intake.py decide nordvik-1 --information 2 --by maja --follow-up --why "We've seen it, too"
       uv run python tools/intake.py hunt nordvik-1        have we met any of this ourselves?
       uv run python tools/intake.py                       what's lying on the desk?
"""

import argparse
import hashlib
import json
import re
from datetime import date
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from promote import ours
from screen import screen

DESK = Path("cti/intake")
SOURCES = json.loads(Path("cti/sources.json").read_text(encoding="utf-8"))
SCHEMA = json.loads(Path("schemas/research-intake.schema.json").read_text(encoding="utf-8"))
NIGHT = Path("data/alert-day/alert-day-v1.jsonl")
KINDS = {
    "url": r"https?://[\w.-]+\.[a-z]{2,}[\w/.?=&%-]*",
    "ip": r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?!\d|\.\d|/\d)",
    "domain": r"(?<![\w./@-])(?:[a-z0-9-]+\.)+[a-z]{2,}(?![\w.-]*\.txt)",
}


def sharp(text: str) -> str:
    """hxxps://a[.]test -> https://a.test. Only for looking, never for opening."""
    return text.replace("[.]", ".").replace("hxxp", "http")


def defused(text: str) -> str:
    """https://a.test -> hxxps://a[.]test. Nobody can click on that by accident."""
    return sharp(text).replace(".", "[.]").replace("http", "hxxp", 1)


def find(text: str) -> list[tuple[str, str]]:
    text, found = sharp(text.lower()), []
    for kind, pattern in KINDS.items():
        found += [(kind, value.rstrip(".")) for value in re.findall(pattern, text)]
        text = re.sub(pattern, " ", text)
    return sorted(set(found))


def record(text: str, source: str, told_by: str, today: date) -> dict:
    found = find(text)
    warnings = [f"talks to the AI: {rule}" for rule in screen(text)]
    warnings += [f"{defused(value)} belongs to us" for _, value in found if ours(value)]
    warnings += [f"wants a whole range: {defused(value)}" for value in re.findall(r"[\d.]+/\d{1,2}\b", sharp(text))]
    return {
        "source": source, "source_rating": SOURCES[source]["rating"], "told_by": told_by,
        "received": today.isoformat(), "sha256": hashlib.sha256(text.encode()).hexdigest(),
        "findings": [{"type": kind, "value": defused(value)} for kind, value in found if not ours(value)],
        "warnings": warnings,
        "information_rating": 6,    # nobody has looked at it yet
        "decision": {"state": "waiting"},
    }


def complaints(tip: dict) -> list[str]:
    checker = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
    return sorted({"/".join(map(str, error.absolute_path)) or error.message for error in checker.iter_errors(tip)})


def save(name: str, tip: dict) -> None:
    if found := complaints(tip):
        raise SystemExit("Refused, nothing was written:\n" + "\n".join(f"  ! {line}" for line in found))
    DESK.mkdir(exist_ok=True)
    (DESK / f"{name}.json").write_text(json.dumps(tip, indent=2) + "\n", encoding="utf-8", newline="\n")


def read(name: str) -> dict:
    return json.loads((DESK / f"{name}.json").read_text(encoding="utf-8"))


def line(name: str, tip: dict) -> str:
    return (f"{name:<13} {tip['source_rating']}{tip['information_rating']}  {tip['decision']['state']:<10} "
            f"{len(tip['findings'])} findings, {len(tip['warnings'])} warnings, told by: {tip['told_by']}")


def hunt(tip: dict) -> dict[str, int]:
    """How often did each finding appear in our own night?"""
    night = NIGHT.read_text(encoding="utf-8").splitlines()
    values = [sharp(one["value"]) for one in tip["findings"]]
    return {value: sum(f'"{value}"' in alert for alert in night) for value in values}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    jobs = parser.add_subparsers(dest="job")
    take = jobs.add_parser("take")
    take.add_argument("file", type=Path)
    take.add_argument("--source", required=True, choices=SOURCES)
    take.add_argument("--told-by", required=True)
    decide = jobs.add_parser("decide")
    decide.add_argument("tip")
    decide.add_argument("--information", required=True, type=int)
    decide.add_argument("--by", required=True)
    decide.add_argument("--why", required=True)
    way = decide.add_mutually_exclusive_group(required=True)
    way.add_argument("--follow-up", dest="state", action="store_const", const="follow up")
    way.add_argument("--put-aside", dest="state", action="store_const", const="put aside")
    jobs.add_parser("hunt").add_argument("tip")
    asked = parser.parse_args()

    if asked.job == "take":
        tip = record(asked.file.read_text(encoding="utf-8"), asked.source, asked.told_by, date.today())
        name = f"{asked.source}-{len(list(DESK.glob(asked.source + '-*.json'))) + 1}"
        save(name, tip)
        print(line(name, tip), *(f"  {one['type']:<7} {one['value']}" for one in tip["findings"]),
              *(f"  ! {warning}" for warning in tip["warnings"]), sep="\n")
    elif asked.job == "decide":
        tip = read(asked.tip)
        tip |= {"information_rating": asked.information,
                "decision": {"state": asked.state, "by": asked.by, "why": asked.why}}
        save(asked.tip, tip)
        print(line(asked.tip, tip))
    elif asked.job == "hunt":
        print(*(f"  {count:>3} times  {defused(value)}" for value, count in hunt(read(asked.tip)).items()), sep="\n")
    else:
        print(*(line(path.stem, read(path.stem)) for path in sorted(DESK.glob("*.json"))), sep="\n")


if __name__ == "__main__":
    main()

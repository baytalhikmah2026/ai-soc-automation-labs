"""Read a case and its linked cases from TheHive and write the incident report.

Usage: uv run tools/casereport.py 85 --out reports/04-payout-break-in.md
       uv run tools/casereport.py --night "Module 4"
"""

import argparse
import json
import re
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from statistics import median

from postroom import send, setting
from replay import COLUMNS, SCOREBOARD

TLP_STRICT, PAP_RED = 3, 3
NUMBERS = re.compile(r"LPM-\d{6}|LQ-ACC-\d{4}")   # a member, a pension account
WORDS = {
    "TruePositive": "true positive", "FalsePositive": "false positive", "InProgress": "in progress",
    "WithImpact": "with impact", "NoImpact": "no impact", "NotApplicable": "impact not decided",
}


def ask(*steps: dict) -> list[dict]:
    """Put one question to TheHive, step by step, as in Lab 36."""
    request = urllib.request.Request(
        f"http://localhost:{setting('THEHIVE_PORT')}/api/v1/query",
        data=json.dumps({"query": steps}).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {setting('THEHIVE_API_KEY')}"},
    )
    with urllib.request.urlopen(request, timeout=60) as answer:
        return json.load(answer)


def clock(milliseconds: int) -> str:
    return f"{datetime.fromtimestamp(milliseconds / 1000, UTC):%Y-%m-%d %H:%M:%S}"


def case(number: int | str, *steps: dict) -> list[dict]:
    return ask({"_name": "getCase", "idOrName": str(number)}, *steps)


def word(status: str) -> str:
    return WORDS.get(status, status.lower())


def shown(fact: dict) -> str:
    """A fact with a red label stays in TheHive. The report only says that it exists."""
    if fact["tlp"] >= TLP_STRICT or fact["pap"] >= PAP_RED:
        return "(protected, only visible in the case)"
    return f"`{fact['data']}`"


def clean(text: str) -> str:
    """The second net: numbers of members that somebody typed into a note or a summary."""
    return NUMBERS.sub("(protected number)", text)


def report(number: int) -> str:
    everything = {"_name": "page", "from": 0, "to": 1, "extraData": ["links"]}
    main = case(number, everything)[0]
    linked = [link["caseNumber"] for link in main["extraData"]["links"]["caseLinks"]]
    cases = sorted([main, *(case(n)[0] for n in linked)], key=lambda c: c["startDate"])
    fields = {field["name"]: field.get("value") for field in main["customFields"]}

    lines = [
        f"# Incident report: {main['title']}", "",
        "| | |", "|---|---|",
        f"| **Case** | #{main['number']}, `{fields.get('correlation-id')}` |",
        f"| **Severity** | {main['severityLabel'].lower()} |",
        f"| **Status** | {word(main['status'])}, {word(main.get('impactStatus') or 'NotApplicable')} |",
        f"| **DORA class** | {fields.get('dora-class') or 'not decided'} |",
        f"| **Members' data involved** | {'yes' if fields.get('member-data') else 'no'} |",
        f"| **Worked by** | {main.get('assignee') or 'nobody yet'} |",
        "", "## Summary", "", main.get("summary") or "(still missing)",
        "", "## What happened (UTC)", "", "| When | Case | What |", "|---|---|---|",
    ]
    lines += [f"| {clock(c['startDate'])} | #{c['number']} | {c['title']} |" for c in cases]

    lines += ["", "## Facts", "", "| Type | Value | TLP | PAP |", "|---|---|---|---|"]
    facts = {(f["dataType"], shown(f)): f for c in cases for f in case(c["number"], {"_name": "observables"})}
    lines += [f"| {kind} | {text} | {f['tlpLabel']} | {f['papLabel']} |" for (kind, text), f in sorted(facts.items())]

    lines += ["", "## What people did", ""]
    for task in sorted(case(number, {"_name": "tasks"}), key=lambda t: (t["group"], t["order"])):
        lines.append(f"- **{task['title']}** ({word(task['status'])}, {task.get('assignee') or 'nobody'})")
        logs = ask({"_name": "getTask", "idOrName": task["_id"]}, {"_name": "logs"})
        lines += [f"  - {clock(log['date'])}: {log['message']}" for log in logs]
    return clean("\n".join(lines) + "\n")


def night(milestone: str) -> None:
    """Which stories did the night leave, and how long did an alert take to become a case?"""
    _, book = send("http://localhost:5678/webhook/book")
    came_in = {row["correlation_id"]: datetime.fromisoformat(row["createdAt"]).timestamp() for row in book}
    waits = []
    for c in sorted(ask({"_name": "listCase"}), key=lambda c: c["number"]):
        number = next((tag[3:] for tag in c["tags"] if tag.startswith("lq:")), None)
        if number not in came_in:
            continue
        waits.append(c["_createdAt"] / 1000 - came_in[number])
        notes = case(c["number"], {"_name": "comments"}, {"_name": "count"})
        print(f"#{c['number']}  {c['severityLabel']:<8} {notes:>3} notes  {c['title']}")
    print(f"{len(waits)} cases, median time to case {median(waits):.0f} s, longest {max(waits):.0f} s")

    fill(milestone, {"Cases opened": len(waits), "Median time to case": f"{median(waits):.0f} s"})


def fill(milestone: str, values: dict[str, object]) -> None:
    """Fill in columns of a scoreboard row that replay.py began."""
    lines = SCOREBOARD.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        cells = line.strip("| ").split(" | ")
        if cells[0] == milestone:
            for column, value in values.items():
                cells[COLUMNS.index(column)] = str(value)
            lines[i] = "| " + " | ".join(cells) + " |"
    SCOREBOARD.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("case", type=int, nargs="?", help="number of the case, without #")
    parser.add_argument("--out", type=Path, help="write the report to this file")
    parser.add_argument("--night", metavar="MILESTONE", help="list the cases of the night, and fill in the scoreboard")
    args = parser.parse_args()
    if args.night:
        return night(args.night)
    if not args.case:
        parser.error("which case? Give its number, or --night")
    text = report(args.case)
    if args.out:
        args.out.write_text(text, encoding="utf-8", newline="\n")
        print(f"written: {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()

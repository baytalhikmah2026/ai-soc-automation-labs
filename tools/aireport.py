"""One page about our AI's probation period, for Elin and Jonas.

Usage: uv run python tools/aireport.py "Module 7" tmp/eval.jsonl --out reports/07-ai-triage.md
"""

import argparse
import json
from pathlib import Path

from ai_audit import notes_in_cases, read, summary, without_a_yes
from ai_eval import count
from ai_log import in_our_words
from casereport import fill

# What holds, whatever the AI writes, and the test that proves it
HOLDS = {
    "It sees only the allowed fields, and members stay covered": "tests/test_redact.py",
    "A known trick rings, and then the AI isn't asked": "tests/test_screen.py",
    "Each quote has to be in the alert, and a verdict is refused": "tests/test_triage.py",
    "Only approved and unchanged runbooks count": "tests/test_runbook.py",
    "No draft without a yes, and no key to the blocklist": "tests/test_review.py",
    "Each use leaves a line, without the content": "tests/test_ai_log.py",
}


def table(head: str, rows: dict) -> list[str]:
    return ["", f"## {head}", "", "| | |", "|---|---|"] + [f"| {name} | {value} |" for name, value in rows.items()]


def examples(exam: list[dict], book: list[dict]) -> list[str]:
    """One of each kind, by number, so that anybody can look it up."""
    found = [f"- Stopped by our own program: exam task `{line['id']}`, {in_our_words(line['result']['why'][0])}"
             for line in exam if line["result"]["status"] == "refused" and line["result"]["why"]][:1]
    for event, words in {"approved": "Accepted", "rejected": "Turned down"}.items():
        found += [f"- {words}: case #{line['case']}, {line['reviewer']}: {line['reason'] or 'no reason given'}"
                  for line in book if line["event"] == event][:1]
    return found


def report(exam: dict, book: dict, unapproved: int, shown: list[str]) -> str:
    exam = dict(exam)
    surprises = exam.pop("surprises")
    exam["confidence"] = ", ".join(f"{word}: {number}" for word, number in sorted(exam["confidence"].items()))
    lines = ["# Our AI on probation"] + table("The sixteen tasks", exam)
    lines += ["", "What went differently than expected:", ""] + ([f"- {surprise}" for surprise in surprises] or ["- nothing"])
    lines += table("In daily life", book)
    lines += ["", "## Three to look up", "", *shown]
    lines += table("What holds the AI, and the proof", {name: f"`{proof}`" for name, proof in HOLDS.items()})
    lines += ["", "## In numbers", "", f"- Human approvals: **{book['accepted by a person']}**",
              f"- Unapproved actions: **{unapproved}**", "",
              "Sixteen tasks are no proof. They show whether something has got worse. The rules: `ai/boundary-policy.md`."]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("milestone", help='for example "Module 7"')
    parser.add_argument("results", type=Path, help="what ai_eval.py run has written")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    exam = [json.loads(line) for line in args.results.read_text(encoding="utf-8").splitlines()]
    lines = read()
    book, slipped = summary(lines), without_a_yes(notes_in_cases(), lines)
    args.out.write_text(report(count(exam), book, len(slipped), examples(exam, lines)), encoding="utf-8", newline="\n")
    fill(args.milestone, {"Human approvals": book["accepted by a person"], "Unapproved actions": len(slipped)})
    print(f"written: {args.out}")


if __name__ == "__main__":
    main()

"""Send a whole night through the front desk or through n8n, or play its log lines for the detective.

Usage: uv run tools/replay.py data/alert-day/alert-day-v1.jsonl --milestone "Module 1"
       uv run tools/replay.py data/alert-day/alert-day-v1.jsonl --milestone "Module 3" --to http://localhost:5678/webhook/alert
       uv run tools/replay.py data/alert-day/alert-day-v1.jsonl --format log [--window 02:17-02:21] [--speed 600]
"""

import argparse
import json
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

from casestub import write_stub
from postroom import send
from validate import read_alerts

SCOREBOARD = Path("reports/scoreboard.md")
COLUMNS = [
    "Milestone", "Alerts in", "Valid", "Rejected", "Duplicates removed", "Cases opened",
    "False positives", "Median time to case", "Human approvals", "Unapproved actions",
]
LATER = "not measured yet"
ALL_NIGHT = "22:00-06:00"


def save_row(row: dict[str, object]) -> None:
    """Add the row to the scoreboard, or replace the row of the same milestone."""
    header = "| " + " | ".join(COLUMNS) + " |"
    lines = ["# Scoreboard", "", header, "|" + "---|" * len(COLUMNS)]
    if SCOREBOARD.exists():
        lines = SCOREBOARD.read_text(encoding="utf-8").splitlines()
    lines = [line for line in lines if not line.startswith(f"| {row['Milestone']} |")]
    lines.append("| " + " | ".join(str(row.get(name, LATER)) for name in COLUMNS) + " |")
    SCOREBOARD.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def play(file: Path, window: str, speed: float) -> None:
    """Print the log line behind every alert, with the same pauses as in the night itself."""
    first, last = window.split("-")
    before = None
    for text in file.read_text(encoding="utf-8").splitlines():
        line = json.loads(text)["raw"]["full_log"]
        when = datetime.strptime(f"2026 {line[:15]}", "%Y %b %d %H:%M:%S")
        if window != ALL_NIGHT and not first <= f"{when:%H:%M}" < last:
            continue
        if before:
            time.sleep((when - before).total_seconds() / speed)
        before = when
        print(line, flush=True)


def deliver(file: Path, url: str, milestone: str) -> None:
    """Send every line to n8n, one after the other, and count the answers."""
    answers = Counter()
    lines = file.read_text(encoding="utf-8").splitlines()
    for n, line in enumerate(lines, 1):
        status, _ = send(url, line.encode())
        answers[status] += 1
        if n % 50 == 0:
            print(f"{n} of {len(lines)}", flush=True)
    accepted, duplicates, refused = answers[202], answers[200], answers[422]
    lost = len(lines) - accepted - duplicates - refused
    print(f"{accepted} accepted, {duplicates} duplicates, {refused} refused, {lost} not taken")
    if lost:
        raise SystemExit("Not everything arrived, so there is no row for the scoreboard.")
    save_row({
        "Milestone": milestone,
        "Alerts in": len(lines),
        "Valid": accepted + duplicates,
        "Rejected": refused,
        "Duplicates removed": duplicates,
    })


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", type=Path)
    parser.add_argument("--milestone")
    parser.add_argument("--format", choices=["alerts", "log"], default="alerts")
    parser.add_argument("--window", default=ALL_NIGHT, help="from-to in UTC, only for --format log")
    parser.add_argument("--speed", type=float, default=1, help="1 is real time, only for --format log")
    parser.add_argument("--to", help="send the alerts to this address in n8n")
    args = parser.parse_args()
    if args.format == "log":
        return play(args.file, args.window, args.speed)
    if not args.milestone:
        parser.error("--milestone is missing")
    if args.to:
        return deliver(args.file, args.to, args.milestone)

    results = read_alerts(args.file)
    good = [alert for _, alert, why in results if not why]
    serious = [alert for alert in good if alert["severity"] in ("high", "critical")]
    for alert in serious:
        print(f"case stub written: {write_stub(alert, Path('reports'))}")
    save_row({
        "Milestone": args.milestone,
        "Alerts in": len(results),
        "Valid": len(good),
        "Rejected": len(results) - len(good),
        "Cases opened": len(serious),
    })
    print(f"{len(results)} in, {len(good)} valid, {len(serious)} cases. Scoreboard: {SCOREBOARD}")


if __name__ == "__main__":
    main()

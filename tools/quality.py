"""How good was the detective? Compare its alerts with what really happened in the replayed night.

Usage: docker exec lq-wazuh-manager cat /var/ossec/logs/alerts/alerts.json | uv run tools/quality.py
       Add --milestone "Module 2" to save the result on the scoreboard.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from replay import save_row

NIGHT = Path("data/alert-day")
REPLAY_LOG = "/var/log/lindqvist/replay.log"
LOUD = 5  # from this level on, a person should have a look


def read_alerts() -> list[dict]:
    """The alerts about the replay, since the detective's last start (rule 502)."""
    alerts = []
    for line in sys.stdin:
        alert = json.loads(line)
        if alert["rule"]["id"] == "502":
            alerts = []
        elif alert["location"] == REPLAY_LOG:
            alerts.append(alert)
    return alerts


def break_in_lines() -> set[str]:
    """The twelve log lines that belong to the intruder, looked up in the solution."""
    ids = json.loads((NIGHT / "manifest.json").read_text(encoding="utf-8"))["break_in"]
    night = map(json.loads, (NIGHT / "alert-day-v1.jsonl").read_text(encoding="utf-8").splitlines())
    return {alert["raw"]["full_log"] for alert in night if alert["correlation_id"] in ids}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--milestone")
    args = parser.parse_args()

    alerts = read_alerts()
    intruder = break_in_lines()
    count = Counter((a["rule"]["level"], a["rule"]["id"], a["full_log"] in intruder) for a in alerts)
    print("level    rule  break-in  other")
    for level, rule in sorted({key[:2] for key in count}, reverse=True):
        print(f"{level:>5}  {rule:>6}  {count[level, rule, True]:>8}  {count[level, rule, False]:>5}")

    seen = {a["full_log"] for a in alerts} & intruder
    false = [a for a in alerts if a["rule"]["level"] >= LOUD and a["full_log"] not in intruder]
    print(f"{len(alerts)} alerts, {len(seen)} of {len(intruder)} break-in lines seen, {len(false)} false positives")
    if args.milestone:
        save_row({"Milestone": args.milestone, "Alerts in": len(alerts), "False positives": len(false)})


if __name__ == "__main__":
    main()

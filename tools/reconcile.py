"""Cash up the post room: is every alert that Wazuh wrote also in n8n's book?

Usage: uv run tools/reconcile.py --since 2026-12-22T14:00:00Z
"""

import argparse
import json
import subprocess
from collections import Counter
from datetime import UTC, datetime, timedelta
from pathlib import Path

from postroom import send

MANAGER = ["docker", "exec", "lq-wazuh-manager", "sh", "-c"]


def in_manager(command: str) -> str:
    return subprocess.run([*MANAGER, command], capture_output=True, text=True, check=True).stdout


def when(text: str) -> datetime:
    return datetime.fromisoformat(text)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--since", type=when, required=True, help="start of the count, in UTC")
    since = parser.parse_args().since

    # What Wazuh wrote (level 3 and up), and what its messenger still holds
    alerts = [json.loads(line) for line in in_manager("cat /var/ossec/logs/alerts/alerts.json").splitlines()]
    written = sum(when(alert["timestamp"]) >= since for alert in alerts)
    waiting = int(in_manager("ls /var/ossec/logs/n8n-waiting 2>/dev/null | wc -l"))

    # What n8n has in its book
    status, rows = send("http://localhost:5678/webhook/book")
    if status != 200:
        raise SystemExit(f"n8n doesn't show the book (answer {status})")
    rows = [row for row in rows if row.get("source") == "wazuh" and when(row["last_seen"]) >= since]
    older = sum(when(row["first_seen"]) < since for row in rows)
    if older:
        raise SystemExit(f"{older} lines in the book began before --since. Start the count earlier")
    taken = sum(row["seen_count"] for row in rows)

    # What the front desk refused
    letters = [json.loads(file.read_text(encoding="utf-8")) for file in Path("dlq").rglob("*.json")]
    refused = len({
        letter["alert"]["alert_id"] for letter in letters
        if letter["stage"] == "validate" and letter["alert"].get("source") == "wazuh" and when(letter["at"]) >= since})

    missing = written - taken - refused - waiting
    print(f"written by Wazuh      {written:5}")
    print(f"in the book           {taken:5}   ({len(rows)} different ones)")
    print(f"refused               {refused:5}")
    print(f"still with messenger  {waiting:5}")
    print(f"missing               {missing:5}")
    print("where they are now:   " + ", ".join(f"{n} {name}" for name, n in Counter(r["status"] for r in rows).items()))

    # Accepted long ago and never finished: a run broke in the middle
    old = datetime.now(UTC) - timedelta(minutes=10)
    stuck = [row["correlation_id"] for row in rows if row["status"] == "accepted" and when(row["createdAt"]) < old]
    for number in stuck:
        print(f"STUCK {number}")
    return 1 if missing or stuck else 0


if __name__ == "__main__":
    raise SystemExit(main())

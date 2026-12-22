"""Go through the tray of dead letters: look, or send them again.

Usage: uv run tools/replay_dlq.py            shows what is waiting
       uv run tools/replay_dlq.py --send     sends it again and moves it to dlq/done
"""

import argparse
import json
from pathlib import Path

from postroom import send

TRAY = Path("dlq")
DOOR = "http://localhost:5678/webhook"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--send", action="store_true")
    args = parser.parse_args()

    files = sorted(TRAY.glob("*.json"))
    for file in files:
        letter = json.loads(file.read_text(encoding="utf-8"))
        print(f"{file.name}  [{letter['stage']}]  {letter['reason']}")
        if not args.send:
            continue
        if not letter["alert"]:
            print(f"  no alert inside: open run {letter['execution_id']} of {letter['workflow']} in n8n")
            continue
        # Refused alerts go through the front desk again, all others straight to the delivery
        door = "alert" if letter["stage"] == "validate" else "replay"
        status, _ = send(f"{DOOR}/{door}", json.dumps(letter["alert"]).encode())
        if status not in (200, 202, 422):
            print(f"  not taken (answer {status}), stays here")
            continue
        (TRAY / "done").mkdir(exist_ok=True)
        file.rename(TRAY / "done" / file.name)
        print("  refused again, a new letter comes" if status == 422 else "  taken, moved to dlq/done")
    print(f"{len(files)} letters in the tray")


if __name__ == "__main__":
    main()

"""Finds the one approved runbook for an alert, or says honestly that there is none.

    uv run python tools/runbook.py find payout-login-ok
    uv run python tools/runbook.py approve failed-login --by maja
"""

import argparse
import hashlib
import json
from datetime import date, timedelta
from pathlib import Path

from redact import BOUNDARY

FOLDER = Path("docs/runbooks")
INDEX = FOLDER / "index.json"
GOOD_FOR = timedelta(days=365)


def fingerprint(entry: dict) -> str:
    """Covers the text of the page, and also its version and the alerts it's meant for."""
    text = (FOLDER / entry["file"]).read_text(encoding="utf-8")
    sealed = json.dumps([entry["id"], entry["version"], entry["rules"], text])
    return "sha256:" + hashlib.sha256(sealed.encode()).hexdigest()


def find(rule: str, today: date | None = None) -> tuple[dict | None, str]:
    """The entry with its text, or None and the reason."""
    today = today or date.today()
    entry = next((e for e in json.loads(INDEX.read_text(encoding="utf-8")) if rule in e["rules"]), None)
    if not entry:
        return None, f"no runbook for {rule}"
    if not entry.get("approved_by"):
        return None, f"{entry['id']} isn't approved yet"
    if fingerprint(entry) != entry["sha256"]:
        return None, f"{entry['id']} was changed after its approval"
    if today > date.fromisoformat(entry["review_by"]):
        return None, f"{entry['id']} is due for a new look since {entry['review_by']}"
    return entry | {"text": (FOLDER / entry["file"]).read_text(encoding="utf-8")}, "approved"


def approve(name: str, by: str) -> None:
    if by not in BOUNDARY["runbook_approvers"]:
        raise SystemExit(f"{by} may not approve a runbook. Ask {' or '.join(BOUNDARY['runbook_approvers'])}.")
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    entry = next((e for e in index if e["id"] == name), None)
    if not entry:
        raise SystemExit(f"no runbook with the id {name}")
    entry |= {"approved_by": by, "approved_on": f"{date.today()}", "review_by": f"{date.today() + GOOD_FOR}",
              "sha256": fingerprint(entry)}
    INDEX.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{name}: approved by {by}, next look on {entry['review_by']}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", choices=["find", "approve"])
    parser.add_argument("name", help="a rule for find, the id of a runbook for approve")
    parser.add_argument("--by")
    args = parser.parse_args()
    if args.what == "approve":
        if not args.by:
            parser.error("an approval needs a name: --by maja")
        approve(args.name, args.by)
        return
    entry, why = find(args.name)
    print(f"{entry['id']}, version {entry['version']}, approved by {entry['approved_by']}" if entry else f"none: {why}")


if __name__ == "__main__":
    main()

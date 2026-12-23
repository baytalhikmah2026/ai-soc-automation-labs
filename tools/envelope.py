"""Were you right? Compares your answer with the sealed envelope, and never gives the solution away.

Usage: uv run python tools/envelope.py ADDRESS ACCOUNT HH:MM     who, as whom, and when did it begin (UTC)?
"""

import json
import sys
from pathlib import Path

NIGHT = Path("data/last-night")


def solution() -> dict[str, str]:
    ids = json.loads((NIGHT / "manifest.json").read_text(encoding="utf-8"))["break_in"]
    lines = map(json.loads, (NIGHT / "last-night.jsonl").read_text(encoding="utf-8").splitlines())
    first = next(alert for alert in lines if alert["correlation_id"] == ids[0])
    seen = {thing["type"]: thing["value"] for thing in first["observables"]}
    return {"address": seen["ip"], "account": seen["user"], "time": first["timestamp"][11:16]}


def compare(answer: dict[str, str], truth: dict[str, str]) -> list[str]:
    return [f"{what:<8} {'right' if answer[what] == truth[what] else 'not yet, look again'}" for what in truth]


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    lines = compare(dict(zip(("address", "account", "time"), sys.argv[1:], strict=True)), solution())
    print("\n".join(lines))
    raise SystemExit(any("not yet" in line for line in lines))


if __name__ == "__main__":
    main()

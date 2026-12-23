"""Which reports are evidence, and is each of them still as it was?

    uv run python tools/evidence_index.py                       check every file in evidence/index.json
    uv run python tools/evidence_index.py add reports/x.md …    write them into the index, or renew their entry
"""

import hashlib
import json
import sys
from datetime import date, timedelta
from pathlib import Path

INDEX = Path("evidence/index.json")
POLICY = Path("policies/retention.json")


def fingerprint(file: Path) -> str:
    return hashlib.sha256(file.read_bytes()).hexdigest()


def years_of_a_case() -> timedelta:
    """A report lives as long as the case that it's about."""
    rules = json.loads(POLICY.read_text(encoding="utf-8"))["keep"]
    return timedelta(days=next(rule["days"] for rule in rules if rule["what"].startswith("cases")))


def read() -> dict[str, dict]:
    return json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else {}


def add(files: list[str], today: date) -> dict[str, dict]:
    """A new fingerprint for each file. The date says when, Git says who."""
    entry = {"since": today.isoformat(), "keep_until": (today + years_of_a_case()).isoformat()}
    return dict(sorted((read() | {file: {"sha256": fingerprint(Path(file)), **entry} for file in files}).items()))


def problems(index: dict[str, dict]) -> list[str]:
    lines = []
    for file, entry in index.items():
        if not Path(file).exists():
            lines.append(f"{file}: missing")
        elif fingerprint(Path(file)) != entry["sha256"]:
            lines.append(f"{file}: changed since {entry['since']}")
    return lines


def main() -> None:
    if sys.argv[1:2] == ["add"] and sys.argv[2:]:
        INDEX.parent.mkdir(exist_ok=True)
        INDEX.write_text(json.dumps(add(sys.argv[2:], date.today()), indent=2) + "\n", encoding="utf-8", newline="\n")
    index = read()
    lines = problems(index)
    print("\n".join(lines) or f"{len(index)} pieces of evidence, and every one is as it was.")
    raise SystemExit(1 if lines else 0)


if __name__ == "__main__":
    main()

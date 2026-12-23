"""Which secrets do we have, and which of them are due? Reads docs/secrets-inventory.md, never a value.

    uv run python tools/inventory.py                    what's due, and what's missing on the page
    uv run python tools/inventory.py renewed NAME       write today's date behind a secret you've just changed
"""

import re
import sys
from datetime import date, timedelta
from pathlib import Path

PAGE = Path("docs/secrets-inventory.md")
ROW = re.compile(r"^\| `(?P<name>[A-Z0-9_]+)` \| (?P<opens>[^|]+) \| (?P<keeper>[^|]+) \| (?P<since>[0-9-]+) \| (?P<every>[^|]+) \|", re.M)
# In .env.example, a secret has one of these in the place of its value
PLACEHOLDER = re.compile(r"^([A-Z0-9_]+)=(?:generate-|run-tools-|make-one-)", re.M)


def on_the_page(text: str) -> dict[str, dict]:
    return {row["name"]: row.groupdict() for row in ROW.finditer(text)}


def in_the_settings() -> set[str]:
    return set(PLACEHOLDER.findall(Path(".env.example").read_text(encoding="utf-8")))


def due(secrets: dict[str, dict], today: date) -> list[str]:
    """Whose time is up? A secret that must never change has the word "never" instead of a number."""
    lines = []
    for name, row in secrets.items():
        if row["every"] == "never":
            continue
        until = date.fromisoformat(row["since"]) + timedelta(days=30 * int(row["every"].split()[0]))
        if until <= today:
            lines.append(f"{name}: due since {until}. Ask {row['keeper']}")
    return lines


def renewed(text: str, name: str, today: date) -> str:
    row = on_the_page(text)[name]
    return re.sub(rf"^(\| `{name}` \|.*?\| ){row['since']}( \|)", rf"\g<1>{today}\g<2>", text, flags=re.M)


def main() -> None:
    text = PAGE.read_text(encoding="utf-8")
    secrets, today = on_the_page(text), date.today()
    if sys.argv[1:2] == ["renewed"] and len(sys.argv) == 3:
        PAGE.write_text(renewed(text, sys.argv[2], today), encoding="utf-8", newline="\n")
        print(f"{sys.argv[2]}: renewed {today}")
        return
    lines = [f"{name}: nobody has written it down" for name in sorted(in_the_settings() - secrets.keys())]
    lines += due(secrets, today)
    print(*lines, f"{len(secrets)} secrets on the page, {len(lines)} of them need you", sep="\n")
    raise SystemExit(1 if lines else 0)


if __name__ == "__main__":
    main()

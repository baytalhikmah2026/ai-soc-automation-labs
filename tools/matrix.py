"""What do we run, under which licence, and how long is somebody looking after it?

Usage: uv run python tools/matrix.py          what needs a decision soon?
       uv run python tools/matrix.py --page   write docs/version-matrix.md again
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

LIST, PAGE = Path("docs/version-matrix.json"), Path("docs/version-matrix.md")
SOON = 60    # days


def read() -> dict:
    return json.loads(LIST.read_text(encoding="utf-8"))


def number(version: str) -> tuple[int, int]:
    """v3.13.7 -> (3, 13). For "does it fit?", that's enough."""
    first, second = re.findall(r"\d+", version)[:2]
    return int(first), int(second)


def misfits(matrix: dict, versions: dict[str, str]) -> list[str]:
    """Which parts can't work together?"""
    return [
        f"{one['part']} needs {one['needs']} {one['from']} to {one['to']}, and not {versions[one['needs']]}"
        for one in matrix["fits"]
        if not number(one["from"]) <= number(versions[one["needs"]]) <= number(one["to"])
    ]


def ends_soon(matrix: dict, today: date) -> list[str]:
    """What will nobody look after any more in 60 days?"""
    left = {one["part"]: (date.fromisoformat(one["kept_until"]) - today).days
            for one in matrix["parts"] if one["kept_until"]}
    return [f"{part}: {days} days left" for part, days in left.items() if days <= SOON]


def page(matrix: dict) -> str:
    lines = ["# What we run", "", f"Looked at on {matrix['looked_at']}. The list behind this page is "
             "`docs/version-matrix.json`.", "", "| Part | Version | Newest | Looked after until | Licence | To do |",
             "|---|---|---|---|---|---|"]
    lines += [f"| {one['part']} | {one['version']} | {one['newest']} | {one['kept_until'] or 'no date'} "
              f"| {one['licence']} | {one['next_step'] or '-'} |" for one in matrix["parts"]]
    lines += ["", "## Licences to read twice", ""]
    lines += [f"- **{one['part']}:** {one['watch']}." for one in matrix["parts"] if "watch" in one]
    lines += ["", "## What has to fit together", ""]
    lines += [f"- {one['part']} takes {one['needs']} {one['from']} to {one['to']}." for one in matrix["fits"]]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    ours = read()
    if "--page" in sys.argv:
        PAGE.write_text(page(ours), encoding="utf-8", newline="\n")
    found = misfits(ours, {one["part"]: one["version"] for one in ours["parts"]}) + ends_soon(ours, date.today())
    print(f"{len(ours['parts'])} parts, {len(found)} of them need you soon")
    print(*(f"  {line}" for line in found), sep="\n")

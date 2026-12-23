"""Who listens to this rule? Shows every rule of ours that builds on it, children and grandchildren.

    uv run python tools/rule_family.py 100101
"""

import sys
from pathlib import Path

from check_attack import rules

OURS = {rule.get("id"): rule for path in sorted(Path("detections/wazuh").glob("*.xml")) for rule in rules(path)}


def words(rule, tag: str) -> set[str]:
    return {word.strip() for item in rule.findall(tag) for word in (item.text or "").split(",") if word.strip()}


def listeners(number: str) -> dict[str, str]:
    """The rules that name this one, or one of its groups, and how they do it."""
    groups = words(OURS[number], "group")
    found = {}
    for other, rule in OURS.items():
        if number in words(rule, "if_sid"):
            found[other] = "looks closer at it"
        elif number in words(rule, "if_matched_sid"):
            found[other] = "counts it"
        elif shared := groups & words(rule, "if_matched_group"):
            found[other] = f"waits for the group {', '.join(shared)}"
    return found


def tree(number: str, depth: int = 0) -> list[str]:
    lines = []
    for other, how in listeners(number).items():
        lines.append(f"{'   ' * depth}└─ {other} (level {OURS[other].get('level')}) {how}")
        lines += tree(other, depth + 1)
    return lines


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in OURS:
        raise SystemExit(f"Which rule? One of: {', '.join(sorted(OURS))}")
    me = OURS[sys.argv[1]]
    print(f"{sys.argv[1]} (level {me.get('level')}) {me.findtext('description')}")
    print("\n".join(tree(sys.argv[1])) or "Nobody listens to this rule.")

"""Where does our data go, and does any of it leave the house?

Usage: uv run python tools/flows.py          which ways lead outside?
       uv run python tools/flows.py --page   write docs/data-flows.md again
"""

import json
import sys
from pathlib import Path

LIST, PAGE = Path("docs/data-flows.json"), Path("docs/data-flows.md")


def read() -> dict:
    return json.loads(LIST.read_text(encoding="utf-8"))


def outside(plan: dict) -> list[dict]:
    """Every way that crosses our own front door."""
    return [flow for flow in plan["flows"] if {flow["from"], flow["to"]} & set(plan["outside"])]


def problems(plan: dict) -> list[str]:
    found = []
    for flow in outside(plan):
        way = f"{flow['from']} to {flow['to']}"
        if flow["personal"]:
            found.append(f"{way}: data about {' and '.join(flow['personal'])} leaves the house")
        if not flow.get("decided_by"):
            found.append(f"{way}: nobody has decided this")
    return found


def picture(plan: dict) -> list[str]:
    """A drawing that GitHub paints by itself. Thick arrows lead outside."""
    lines = ["```mermaid", "flowchart LR"]
    lines += [f"  {name}([{name}])" for name in plan["outside"]]
    for flow in plan["flows"]:
        arrow = "==>" if flow in outside(plan) else "-->"
        lines.append(f"  {flow['from']} {arrow} {flow['to']}")
    return lines + ["```"]


def page(plan: dict) -> str:
    lines = ["# Where our data goes", "", f"Looked at on {plan['looked_at']}. The list behind this page is "
             "`docs/data-flows.json`. It shows the ways our data takes. Most health checks, and doors only for "
             "looking in, aren't on it.", "", *picture(plan), "", "| From | To | What | About whom | Why |",
             "|---|---|---|---|---|"]
    lines += [f"| {flow['from']} | {flow['to']} | {flow['what']} | {', '.join(flow['personal']) or 'nobody'} "
              f"| {flow['why']} |" for flow in plan["flows"]]
    lines += ["", "## Ways that lead outside", ""]
    lines += [f"- **{flow['from']} to {flow['to']}:** {flow['what']}. Decided by: "
              f"{flow.get('decided_by') or 'NOBODY'}." for flow in outside(plan)]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    ours = read()
    if "--page" in sys.argv:
        PAGE.write_text(page(ours), encoding="utf-8", newline="\n")
    print(f"{len(ours['flows'])} ways, {len(outside(ours))} of them lead outside")
    print(*(f"  {line}" for line in problems(ours)), sep="\n")

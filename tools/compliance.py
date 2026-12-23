"""Which rule asks for what, what can we show for it, and what's still missing?

Usage: uv run python tools/compliance.py              the short answer
       uv run python tools/compliance.py page         write docs/compliance.md again
       uv run python tools/compliance.py sign elin    a person has read it: remember every proof as it is now
       uv run python tools/compliance.py signed       has anything changed since then?
"""

import json
import sys
from datetime import date
from pathlib import Path

from evidence_index import fingerprint, problems

LIST, PAGE = Path("docs/compliance.json"), Path("docs/compliance.md")
SIGNED = Path("evidence/sign-off.json")


def read() -> dict:
    return json.loads(LIST.read_text(encoding="utf-8"))


def state(rule: dict) -> str:
    """Three words, and none of them is 'compliant'. That's for a lawyer to say."""
    if not rule["proof"]:
        return "open"
    return "partly" if rule.get("gap") else "can be shown"


def page(plan: dict) -> str:
    lines = ["# What the rules ask, and what we can show", "",
             f"Looked at on {plan['looked_at']}. The list behind this page is `docs/compliance.json`.", "",
             "This page isn't legal advice, and it doesn't say that we're compliant. It says where to look.", "",
             "| Rule | What it asks, in our words | Our proof | State |", "|---|---|---|---|"]
    for rule in plan["rules"]:
        proof = ", ".join(f"[{Path(file).name}](../{file})" for file in rule["proof"]) or "none"
        lines.append(f"| {rule['rule']} | {rule['asks']} | {proof} | {state(rule)} |")
    lines += ["", "## What's still missing", ""]
    lines += [f"- **{rule['rule']}:** {rule['gap']}." for rule in plan["rules"] if rule.get("gap")]
    return "\n".join(lines) + "\n"


def sign(plan: dict, who: str, today: date) -> dict:
    files = sorted({file for rule in plan["rules"] for file in rule["proof"]} | {LIST.as_posix()})
    return {"by": who, "on": today.isoformat(),
            "files": {file: {"sha256": fingerprint(Path(file)), "since": today.isoformat()} for file in files}}


def main() -> None:
    plan, job = read(), sys.argv[1] if len(sys.argv) > 1 else "short"
    if job == "page":
        PAGE.write_text(page(plan), encoding="utf-8", newline="\n")
    if job == "sign":
        who = sys.argv[2]
        if who != "elin":
            raise SystemExit("Only Elin signs this page. The management can't pass that on (DORA Art. 5).")
        SIGNED.write_text(json.dumps(sign(plan, who, date.today()), indent=2) + "\n", encoding="utf-8", newline="\n")
    if job in ("sign", "signed"):
        paper = json.loads(SIGNED.read_text(encoding="utf-8"))
        changed = problems(paper["files"])
        print(f"signed by {paper['by']} on {paper['on']}, {len(paper['files'])} files")
        print("\n".join(f"  ! {line}" for line in changed) or "  every one is as it was on that day")
        raise SystemExit(1 if changed else 0)
    states = [state(rule) for rule in plan["rules"]]
    print(f"{len(states)} rules: " + ", ".join(f"{states.count(word)} {word}" for word in ("can be shown", "partly", "open")))


if __name__ == "__main__":
    main()

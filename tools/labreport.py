"""One page about a night: what the laboratory found, and what we did about it.

Usage: uv run tools/labreport.py "Module 5" --out reports/05-enrichment-and-response.md
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

from casereport import ask, case, clean, fill, shown
from evidence import INSTRUMENT

AUDIT = Path("cortex/blocklist/audit.jsonl")
DONE = ("blocked", "unblocked")


def findings() -> dict[str, dict]:
    """Every address in the cases that n8n opened: what the laboratory says, and in which cases it appears."""
    found = defaultdict(lambda: {"score": None, "confidence": "not examined", "cases": []})
    for c in ask({"_name": "listCase"}, {"_name": "filter", "_field": "_createdBy", "_value": "n8n@lindqvist.test"}):
        for fact in case(c["number"], {"_name": "observables"}):
            if fact["dataType"] != "ip":
                continue
            entry = found[shown(fact)]
            entry["cases"].append(c["number"])
            for label in fact["reports"].get(INSTRUMENT, {}).get("taxonomies", []):
                entry[label["predicate"].lower()] = label["value"]
    return found


def actions(cases: set[int]) -> list[dict]:
    """The lines of the audit that belong to these cases."""
    lines = AUDIT.read_text(encoding="utf-8").splitlines() if AUDIT.exists() else []
    return [line for line in map(json.loads, lines) if line["case"] in cases]


def count(audit: list[dict]) -> dict[str, int]:
    """Two numbers for the scoreboard. An approval counts once, even if it covers the way back, too."""
    done = [line for line in audit if line["result"] in DONE]
    return {
        "Human approvals": len({(line["case"], line["address"], line["approved_by"]) for line in done if line["approved_by"]}),
        "Unapproved actions": sum(1 for line in done if not line["approved_by"]),
    }


def report(found: dict[str, dict], audit: list[dict], numbers: dict[str, int]) -> str:
    known = {a: e for a, e in found.items() if e["score"] not in (None, "unknown")}
    lines = ["# Enrichment and response", "", "## What the laboratory found", "",
             "| Address | Score | Confidence | Cases |", "|---|---|---|---|"]
    for address, e in sorted(known.items(), key=lambda item: -int(item[1]["score"].split("/")[0])):
        lines.append(f"| {address} | {e['score']} | {e['confidence']} | {', '.join(f'#{n}' for n in sorted(e['cases']))} |")
    strangers = [f"{address} ({e['confidence']})" for address, e in found.items() if address not in known]
    lines += ["", f"**Nobody knows these yet:** {', '.join(strangers) or 'none'}"]

    lines += ["", "## What we did", "",
              "| When (UTC) | Action | Address | Case | Asked | Approved | Result |", "|---|---|---|---|---|---|---|"]
    for a in audit:
        result = a["result"] + (f": {a['reason']}" if "reason" in a else "")
        lines.append(f"| {a['time'][:16].replace('T', ' ')} | {a['action']} | `{a['address']}` | #{a['case']} "
                     f"| {a['requested_by'] or '-'} | {a['approved_by'] or '-'} | {result} |")
    lines += ["", "## In numbers", ""] + [f"- {name}: **{number}**" for name, number in numbers.items()]
    lines += ["", "The rules behind it: `docs/responders/lab-blocklist.md`. No firewall reads the lab blocklist."]
    return clean("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("milestone", help='for example "Module 5"')
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    found = findings()
    audit = actions({number for entry in found.values() for number in entry["cases"]})
    numbers = count(audit)
    args.out.write_text(report(found, audit, numbers), encoding="utf-8", newline="\n")
    fill(args.milestone, numbers)
    print(f"written: {args.out}")


if __name__ == "__main__":
    main()

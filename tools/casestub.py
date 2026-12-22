"""Turn one good alert into a case stub: the first page of a case file.

Usage: uv run tools/casestub.py ALERT.json [--out reports]
"""

import argparse
import hashlib
import json
from pathlib import Path

from validate import read_alerts

PAGE = """# Case {correlation_id}: {title}

| | |
|---|---|
| **Severity** | {severity} |
| **When (UTC)** | {timestamp} |
| **Machine** | {asset} |
| **Detected by** | {rule} |
| **ATT&CK** | {techniques} |
| **May contain member data** | {member_data} |

## What we saw

{observables}

## What to do

{runbook}

## Decision (a person fills this in)

- What happened:
- Decision:
- Approved by:
- Closed at:

## Evidence

Original log line:

    {log}

SHA-256 of the alert: `{sha256}`
"""


def write_stub(alert: dict, out: Path) -> Path:
    """Fill in the page and save it. The alert must have passed the front desk."""
    rule, asset = alert["rule"], alert["asset"]
    runbook = Path("docs/runbooks") / f"{rule['id']}-alert.md"
    page = PAGE.format(
        correlation_id=alert["correlation_id"],
        title=alert["title"],
        severity=alert["severity"],
        timestamp=alert["timestamp"],
        asset=f"{asset['name']} ({asset['id']}, {asset['ip']})",
        rule=f"{rule['name']} (`{rule['id']}`)",
        techniques=", ".join(m["technique_id"] for m in alert.get("mitre", [])) or "none given",
        member_data="yes" if alert["member_data"] else "no",
        observables="\n".join(f"- {o['type']} `{o['value']}` ({o['role']})" for o in alert["observables"]),
        runbook=f"Follow [{runbook.name}](../{runbook.as_posix()})." if runbook.exists()
        else "No runbook for this rule yet. Ask Tier 2.",
        log=alert.get("raw", {}).get("full_log", "not included"),
        sha256=hashlib.sha256(json.dumps(alert, sort_keys=True).encode()).hexdigest(),
    )
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"case-stub-{alert['correlation_id']}.md"
    path.write_text(page, encoding="utf-8", newline="\n")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("alert", type=Path)
    parser.add_argument("--out", type=Path, default=Path("reports"))
    args = parser.parse_args()

    label, alert, why = read_alerts(args.alert)[0]
    if why:
        print(f"NO CASE for {label}: " + "; ".join(why))
        return 1
    print(f"case stub written: {write_stub(alert, args.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

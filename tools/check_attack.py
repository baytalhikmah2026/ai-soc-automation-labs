"""Check the ATT&CK numbers in our Wazuh rules, and show what they cover.

Usage: uv run tools/check_attack.py
"""

import json
from pathlib import Path
from xml.etree import ElementTree

ATTACK = json.loads(Path("detections/attack-v20.1.json").read_text(encoding="utf-8"))["techniques"]


def rules(path: Path):
    """Read a rule file. It may hold several groups side by side, so we put a frame around them."""
    return ElementTree.fromstring(f"<all>{path.read_text(encoding='utf-8')}</all>").iter("rule")


def main() -> None:
    wrong = 0
    for path in sorted(Path("detections/wazuh").glob("*.xml")):
        for rule in rules(path):
            numbers = [item.text.strip() for item in rule.findall("mitre/id")]
            if not numbers:
                print(f"{rule.get('id')}  no technique yet")
            for number in numbers:
                entry = ATTACK.get(number)
                if entry is None:
                    print(f"{rule.get('id')}  WRONG: {number} doesn't exist in ATT&CK 20.1")
                elif "replaced_by" in entry:
                    print(f"{rule.get('id')}  WRONG: {number} was withdrawn, use {entry['replaced_by'] or 'another one'}")
                else:
                    print(f"{rule.get('id')}  {number}  {entry['name']}  ({', '.join(entry['tactics'])})")
                    continue
                wrong += 1
    print(f"{wrong} wrong")
    raise SystemExit(1 if wrong else 0)


if __name__ == "__main__":
    main()

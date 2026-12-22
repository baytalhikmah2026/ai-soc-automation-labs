# Lab 18 Stretch Challenge: solution

Goal: build the short ATT&CK list yourself, and compare it with ours.

MITRE's original is about 50 MB, so it goes into `tmp/`, which Git ignores:

```bash
mkdir -p tmp
curl -fsSL -o tmp/enterprise-attack-20.1.json \
  https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack-20.1.json
jq '[.objects[] | select(.type == "attack-pattern")] | length' tmp/enterprise-attack-20.1.json
```

```text
867
```

A technique is called `attack-pattern` in there. Save this program as `tmp/attack_list.py`:

```python
"""Make the short ATT&CK list from MITRE's full download.

Usage: uv run tmp/attack_list.py tmp/enterprise-attack-20.1.json tmp/my-list.json
"""

import hashlib
import json
import sys
from pathlib import Path


def number(item: dict) -> str:
    return next(ref["external_id"] for ref in item["external_references"] if ref["source_name"] == "mitre-attack")


def main() -> None:
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    content = source.read_bytes()
    objects = json.loads(content)["objects"]
    techniques = {item["id"]: item for item in objects if item["type"] == "attack-pattern"}
    replaced = {
        item["source_ref"]: item["target_ref"] for item in objects
        if item["type"] == "relationship" and item["relationship_type"] == "revoked-by"
    }

    rows = {}
    for key, item in techniques.items():
        row = {"name": item["name"], "tactics": [phase["phase_name"] for phase in item.get("kill_chain_phases", [])]}
        if item.get("revoked"):
            row["replaced_by"] = number(techniques[replaced[key]])
        elif item.get("x_mitre_deprecated"):
            row["replaced_by"] = ""
        rows[number(item)] = row

    lines = [f"    {json.dumps(key)}: {json.dumps(rows[key], ensure_ascii=False)}" for key in sorted(rows)]
    target.write_text(
        '{\n  "version": "20.1",\n'
        f'  "made_from_sha256": "{hashlib.sha256(content).hexdigest()}",\n'
        '  "techniques": {\n' + ",\n".join(lines) + "\n  }\n}\n",
        encoding="utf-8", newline="\n",
    )
    print(f"{len(rows)} techniques, {sum('replaced_by' in row for row in rows.values())} of them withdrawn: {target}")


if __name__ == "__main__":
    main()
```

```bash
uv run tmp/attack_list.py tmp/enterprise-attack-20.1.json tmp/my-list.json
diff tmp/my-list.json detections/attack-v20.1.json && echo same
```

```text
867 techniques, 161 of them withdrawn: tmp/my-list.json
same
```

The withdrawn numbers sit in the *relationships*: objects that say "this one was replaced by that one"
(`revoked-by`). And because the fingerprint of the original is written into the list, anybody can check later
which file it was made from.

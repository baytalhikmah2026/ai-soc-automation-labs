# Stretch solution, Lab 75: the paper for the tasting table

Save this as `tools/table.py`:

```python
"""The paper for the tasting table: which rules has this branch changed, and who listens to them?"""

import subprocess
from pathlib import Path
from xml.etree import ElementTree

from rule_family import OURS, tree


def on_main(path: Path) -> dict[str, str]:
    """The rules of this file as they are on main. A new file isn't there yet."""
    old = subprocess.run(["git", "show", f"main:{path.as_posix()}"], capture_output=True, text=True).stdout
    return {rule.get("id"): ElementTree.tostring(rule, encoding="unicode").strip()
            for rule in ElementTree.fromstring(f"<all>{old}</all>").iter("rule")}


before = {number: text for path in Path("detections/wazuh").glob("*.xml") for number, text in on_main(path).items()}
now = {number: ElementTree.tostring(rule, encoding="unicode").strip() for number, rule in OURS.items()}

for number in sorted(before.keys() | now.keys()):
    if before.get(number) != now.get(number):
        what = "new" if number not in before else "gone" if number not in now else "changed"
        print(f"{number}  {what}")
        print("\n".join(tree(number)) if number in now else "   Look for rules that still name it!")
```

On the branch `less-noise`, `uv run python tools/table.py` said:

```text
100101  changed
└─ 100130 (level 10) counts it
   └─ 100133 (level 12) waits for the group authentication_failures
```

It compares the rules themselves, and not the lines of the file. So a new comment or a line break isn't reported, and a
rule that has only moved isn't, either. And a rule that's *gone* is the most interesting case of all: the others that
still name it won't complain. They'll just never ring again.

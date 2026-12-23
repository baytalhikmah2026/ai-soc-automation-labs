# Stretch solution, Lab 77: the playbook as a picture

Save this as `tools/playbook_map.py`:

```python
"""Draws a playbook as a Mermaid diagram. GitHub shows it as a picture.

    uv run python tools/playbook_map.py playbooks/credential-attack.json > docs/credential-attack-map.md
"""

import json
import sys
from pathlib import Path

from playbook import doors, restricts


def draw(playbook: dict) -> list[str]:
    steps = playbook["workflow"]
    short = {name: f"s{number}" for number, name in enumerate(steps)}
    lines = ["flowchart TD"]
    for name, step in steps.items():
        text = step.get("name", step["type"])
        left, right = ("{", "}") if step["type"].endswith("condition") else ("([", "])") if step["type"] in ("start", "end") else ("[", "]")
        lines.append(f'    {short[name]}{left}"{text}"{right}')
        for word, target in doors(step):
            label = {"on_true": "|yes|", "on_false": "|no|"}.get(word, "")
            lines.append(f"    {short[name]} -->{label} {short[target]}")
        if restricts(step):
            lines.append(f"    style {short[name]} stroke:#c0392b,stroke-width:3px")
    return lines


if __name__ == "__main__":
    book = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(f"# {book['name']}\n\n```mermaid", *draw(book), "```", sep="\n")
```

```bash
uv run python tools/playbook_map.py playbooks/credential-attack.json > docs/credential-attack-map.md
```

Put the file on GitHub, or paste the text between the fences into https://mermaid.live, and you see the picture. Our
playbook is marked TLP:CLEAR, so it may go there. The step that blocks something has a red frame, so everybody sees at
once where the yes has to come before.

The picture is *made from* the playbook. Never change it by hand, or you have two recipes again.

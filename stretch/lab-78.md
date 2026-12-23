# Stretch solution, Lab 78: the menu as a table

Save this as `tools/menu.py`:

```python
"""Prints the menu as a table for people.

    uv run python tools/menu.py > docs/openapi/README.md
"""

from pathlib import Path

import yaml


def rows(menu: dict) -> list[str]:
    lines = []
    for path, door in menu["paths"].items():
        houses = " and ".join(place["url"].split("//")[1].split("/")[0] for place in door.get("servers", menu["servers"]))
        for method in ("get", "post"):
            if method in door:
                dish = door[method]
                key = "token" if dish.get("security", menu["security"]) else "none"
                lines.append(f"| {houses} | `{method.upper()} {path}` | {key} | {', '.join(dish['responses'])} | {dish['summary']} |")
    return lines


if __name__ == "__main__":
    MENU = yaml.safe_load(Path("docs/openapi/soc-api.yaml").read_text(encoding="utf-8"))
    print(f"# {MENU['info']['title']}\n\nMade from `soc-api.yaml` by `tools/menu.py`. Don't change it by hand.\n")
    print("| House | Door | Key | Answers | What for |\n|---|---|---|---|---|", *rows(MENU), sep="\n")
```

```bash
uv run python tools/menu.py > docs/openapi/README.md
```

The column "Key" shows it at a glance: four doors of the checker have no key at all. That is fine as long as only our own
containers reach them. Keep it in mind for Module 9, where every key in the house gets looked at.

The table is made from the menu. Never change it by hand, or you have two menus.

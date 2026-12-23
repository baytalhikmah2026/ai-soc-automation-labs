# Stretch solution, Lab 76: what exactly has changed in this box?

Save this as `tools/workflow_diff.py`:

```python
"""What exactly has changed in this workflow? Git on the left, n8n on the right.

    uv run python tools/workflow_diff.py lq-book
"""

import sys

from workflows import differences, export, in_git, parts


def leaves(value, way: str = "") -> dict[str, object]:
    """A nested value as a flat list: parameters.options.timeout = 5"""
    if isinstance(value, dict | list) and value:
        pairs = value.items() if isinstance(value, dict) else enumerate(value)
        return {place: leaf for key, inner in pairs for place, leaf in leaves(inner, f"{way}.{key}".lstrip(".")).items()}
    return {way: value}


def explain(one: dict, other: dict) -> list[str]:
    left, right, lines = parts(one), parts(other), []
    for name in differences(one, other):
        before, after = leaves(left.get(name, {})), leaves(right.get(name, {}))
        for place in sorted(before.keys() | after.keys()):
            if before.get(place) != after.get(place):
                lines.append(f"{name}: {place or 'everything'}: {before.get(place, 'nothing')} -> {after.get(place, 'nothing')}")
    return lines


if __name__ == "__main__":
    name = sys.argv[1]
    print("\n".join(explain(in_git()[name], export("saved")[name])) or "The same in both places.")
```

After somebody has switched off the box in `lq-book`:

```bash
uv run python tools/workflow_diff.py lq-book
```

```text
box Read all rows: disabled: nothing -> True
```

One line instead of two long JSON files. It's what you put on the tasting table when you review a workflow.
`leaves` does the main work: it turns a tree into a flat list, and two flat lists are easy to compare.

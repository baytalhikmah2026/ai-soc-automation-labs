# Stretch solution, Lab 71: a catalogue of all tools

Every tool in this project says in its first line what it's for. So nobody has to write a list by hand. We only have
to collect the lines. Save this as `tools/catalogue.py`:

```python
"""The catalogue: every tool and what it's for, taken from its own first line."""

import ast
from pathlib import Path


def first_line(tool: Path) -> str:
    text = tool.read_text(encoding="utf-8")
    if tool.suffix == ".py":
        return (ast.get_docstring(ast.parse(text)) or "").split("\n")[0]
    return text.splitlines()[1].lstrip("# ")


if __name__ == "__main__":
    for tool in sorted(Path("tools").glob("*.*")):
        if tool.suffix in (".py", ".sh"):
            print(f"{tool.name:<20} {first_line(tool) or '(says nothing)'}")
```

A Python file keeps its first line in the docstring, and a Bash file keeps it in line 2, below `#!/usr/bin/env bash`.

And two changes in the `Makefile`:

```make
.PHONY: help test owners check tools
```

```make
## make tools    every tool, and what it's for
tools:  ; @uv run python tools/catalogue.py
```

Here `.PHONY` isn't a matter of taste. There *is* a folder called `tools`, so without it, `make tools` would only
answer `make: 'tools' is up to date.`

```text
ageing.py            How fresh is what we know?
ai.sh                Runs one of our tools inside the checker, the only one with a key to the AI's room.
ai_audit.py          Reads the visitors' book of the AI, and asks the uncomfortable questions.
...
```

If a tool says nothing about itself, you see it here at once. That's the second use of a catalogue: it shows the gaps.

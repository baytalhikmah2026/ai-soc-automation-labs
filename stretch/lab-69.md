# Stretch solution, Lab 69: a chain of fingerprints

Two functions and a check. You can try them out without touching the real book:

```python
import hashlib, json
START = "0" * 64


def fingerprint(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def add(lines: list[str], entry: dict) -> list[str]:
    before = fingerprint(lines[-1]) if lines else START
    return [*lines, json.dumps(entry | {"before": before}, sort_keys=True)]


def broken_at(lines: list[str]) -> int | None:
    before = START
    for number, text in enumerate(lines, start=1):
        if json.loads(text)["before"] != before:
            return number
        before = fingerprint(text)
    return None


book = []
for event in ("drafted", "approved", "drafted", "rejected"):
    book = add(book, {"event": event, "case": 63})
print("as written:      ", broken_at(book) or "the chain is whole")
print("page 2 torn out: ", f"broken at line {broken_at(book[:1] + book[2:])}")
changed = [book[0], book[1].replace("approved", "rejected"), *book[2:]]
print("line 2 changed:  ", f"broken at line {broken_at(changed)}")
print("last page gone:  ", broken_at(book[:-1]) or "the chain is whole")
```

```text
as written:       the chain is whole
page 2 torn out:  broken at line 2
line 2 changed:   broken at line 3
last page gone:   the chain is whole
```

**Look at the third row.** Line 2 was changed, and line 3 complains, because its `before` doesn't fit any more.

**And look at the last row!** If somebody tears out the *last* page, the chain doesn't notice. There's nobody after it who
could complain. So you have to keep the newest fingerprint in a second place, one that the same person can't reach. For
example, once a day in a mail to Jonas: "The book has 214 lines, and the last one ends in `9c1f…`."

To use it for real, `before` goes into `schemas/ai-use.schema.json`, and `write` in `tools/ai_log.py` reads the last line
before it adds a new one, inside the lock. And `--tidy` then has a new problem: whoever deletes old lines breaks the chain.
You'd have to start a new book each month instead, and throw away whole books.

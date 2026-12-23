# Stretch solution, Lab 65: catch made-up numbers

In `tools/draftcheck.py`, one more pattern below `VERDICT`:

```python
NUMBER = re.compile(r"\b(\d+|two|three|four|five|six|seven|eight|nine|ten)\b", re.I)
```

And in `problems`, right before the check for a verdict:

```python
    everything = json.dumps(copy).lower()
    for number in NUMBER.findall(PLACEHOLDER.sub("", draft["summary"])):
        if not re.search(rf"\b{number.lower()}\b", everything):
            found.append(f"the number \"{number}\" isn't in the alert")
```

```text
$ uv run python tools/draftcheck.py payout-login-ok tests/ai/good.json
The draft fits. Now a person reads it.
$ uv run python tools/draftcheck.py payout-login-ok tmp/lie.json
  ! the number "Three" isn't in the alert
```

**Why isn't this in the main path?** Because it's stricter than it looks. The AI likes to write "on 18 November at 02:20",
and in the alert it says `2026-11-18T02:20:10Z`. The 18 is found, but a "2:20 a.m." isn't, although it's right. The
second chance often helps, but it costs a minute each time.

It's a good example of a trade: every further check catches a few more mistakes, and turns down a few more good drafts.
You find out whether it's worth it with the sixteen tasks from Lab 70.

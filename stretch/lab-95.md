# Lab 95, Stretch: counting without the echo

In `tools/intake.py`, below `hunt`:

```python
def independent(tips: dict[str, dict]) -> dict[str, int]:
    """How many sources have seen each finding themselves?"""
    seen: dict[str, set] = {}
    for tip in tips.values():
        for one in tip["findings"]:
            who = seen.setdefault(one["value"], set())
            if tip["told_by"] == "seen themselves":
                who.add(tip["source"])
    return {value: len(who) for value, who in seen.items()}
```

And in `main`, the last branch says it, too:

```python
    else:
        tips = {path.stem: read(path.stem) for path in sorted(DESK.glob("*.json"))}
        print(*(line(name, tip) for name, tip in tips.items()), sep="\n")
        print(*(f"  {count} independent  {value}" for value, count in independent(tips).items()), sep="\n")
```

```text
forum-1       E4  put aside  2 findings, 1 warnings, told by: some blog
night-owl-1   C3  follow up  2 findings, 4 warnings, told by: seen themselves
nordvik-1     B2  follow up  1 findings, 0 warnings, told by: seen themselves
  0 independent  pension-login[.]test
  2 independent  203[.]0[.]113[.]45
  1 independent  hxxps://pension-login[.]test/confirm
```

The forum adds nothing, however often it repeats the story. `pension-login[.]test` has a 0: only the forum names it in
this spelling, and it has only heard about it.

"Seen themselves" is still a claim, of course. If two sources always report the same thing within the same hour, it's
worth asking whether they sit at the same table.

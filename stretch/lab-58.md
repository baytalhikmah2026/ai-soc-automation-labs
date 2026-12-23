# Lab 58 Stretch Challenge: solution

Goal: which gate stops how many facts, over all cases?

```bash
PYTHONPATH=tools uv run python - <<'PY'
from collections import Counter

from casereport import ask
from promote import gate

facts = ask({"_name": "listObservable"})
for why, count in Counter(gate(fact) or "may go to the board" for fact in facts).most_common():
    print(f"{count:>4}  {why}")
PY
```

The numbers depend on your own cases. In one practice SOC it looked like this:

```text
  98  this kind never leaves the house
  12  nobody has marked it as an IOC
   2  it belongs to us
   2  may go to the board
```

The program only counts and never prints a value, so you may show this list to anybody.

Most facts stop at the first gate, because machines and accounts are in every case. The interesting line is "nobody has marked it as an IOC". It isn't a mistake: it's the pile of things that nobody has looked at yet.

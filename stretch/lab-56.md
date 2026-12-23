# Lab 56 Stretch Challenge: solution

Goal: what would change if we trusted indicators for longer?

```bash
PYTHONPATH=tools uv run python - <<'PY'
from ageing import POLICY, lifespan

longer = {**POLICY, "lifetime": 120}
for name, base in (("high", 95), ("moderate", 55)):
    print(f"{name:<9} ours: {lifespan(base):4.1f} days   with 120: {lifespan(base, longer):4.1f} days")
PY
```

```text
high      ours: 42.1 days   with 120: 56.2 days
moderate  ours: 18.6 days   with 120: 24.8 days
```

`{**POLICY, "lifetime": 120}` makes a copy of the policy with one value changed. The real one stays as it is.

A third more lifetime gives a third more days. Is that better? You'd keep more real hits, and you'd also have more false alarms from addresses that belong to somebody else by now. Two weeks more would make sense for a file hash, because a file never changes hands. For an address, probably not.

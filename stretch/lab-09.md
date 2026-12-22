# Lab 9 Stretch Challenge: solution

Goal: `--summary` tells which fields cause the most trouble.

Two changes in `tools/validate.py`. First the new option, below the line with `--rejects`:

```python
    parser.add_argument("--summary", action="store_true", help="count the reasons by field")
```

Then the counting, directly above `if args.rejects:`:

```python
    if args.summary:
        fields = Counter(reason.split(" ")[0] for _, _, why in rejected for reason in why)
        for field, count in fields.most_common():
            print(f"{count:4} {field}")
```

`Counter` is part of Python. It needs one more import, below `import json`:

```python
from collections import Counter
```

```bash
uv run tools/validate.py data/alert-day/alert-day-v1.jsonl --summary | tail -7
```

```text
394 valid, 6 rejected
   2 $.timestamp
   2 $
   1 $.severity
   1 $.observables[0].value
   1 $.rule.level
```

A lonely `$` means the alert as a whole: once a field was missing, once there was one too many.

There are seven reasons for six alerts, because the broken time gets two complaints.

The later labs don't need this option. Go back with `git restore tools/validate.py`, or keep it if
you like it.

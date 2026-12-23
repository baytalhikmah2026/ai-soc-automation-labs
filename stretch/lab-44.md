# Lab 44 Stretch Challenge: solution

Goal: find the hidden letter in a name that the instrument called `valid`.

```bash
for name in portal.xn--lndqvist-c2a.test portal.lindqvist.test; do
  uv run python -c '
import sys
name = sys.argv[1]
real = ".".join(part.encode().decode("idna") for part in name.split("."))
verdict = "plain" if real.isascii() else "hidden letters: " + " ".join(c for c in real if not c.isascii())
print(f"{name}  ->  {real}  ({verdict})")' "$name"
done
```

```text
portal.xn--lndqvist-c2a.test  ->  portal.líndqvist.test  (hidden letters: í)
portal.lindqvist.test  ->  portal.lindqvist.test  (plain)
```

The instrument only looks at the beginning of the whole name. Our three lines take the name apart at the dots and
translate *each* part. `idna` is the built-in translator for such names, and `isascii()` asks: are there only the plain
letters of the alphabet in it?

Even this doesn't catch everything. `portal.lindqvist-login.test` has only plain letters, and it still isn't ours.
For that, there's step 3 of the runbook: read the name from the right to the left.

# Stretch solution, Lab 67: search by words

```bash
PYTHONPATH=tools uv run python - <<'PY'
import re
from pathlib import Path


def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z]{4,}", text.lower())}


question = words("Payout file changed outside the payout run")
for page in sorted(Path("docs/runbooks").glob("*.md")):
    shared = question & words(page.read_text(encoding="utf-8"))
    print(f"{len(shared)}  {page.name:<24} {', '.join(sorted(shared))}")
PY
```

```text
3  failed-login.md          changed, file, payout
3  file-or-name-check.md    changed, file, payout
1  payout-test-alert.md     payout
```

**Where does it go wrong?** It's a draw! The page about failed logins mentions a changed payout file, too, in passing. So
it gets just as many points as the page that's really about files. The search counts words, and it doesn't understand any
of them. If you simply take the first one on the list, you get the wrong page.

**How could it get better?** Count rare words more than common ones. That's what search engines have done for decades. Or
compare the *meaning* of sentences, with a second AI model that turns each text into a long row of numbers (an embedding).
Both are good ideas if you have thousands of pages and questions in free words.

We have three pages, and each alert says which rule it comes from. A list that a person has approved is never wrong by
accident. That's why the list stays.

"""Does a draft of the AI keep to the form, and does it stay with what the alert really says?

    uv run python tools/draftcheck.py payout-login-ok tests/ai/good.json
"""

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

from redact import leaks, pick, redact

SCHEMA = json.loads(Path("schemas/ai-triage.schema.json").read_text(encoding="utf-8"))
PLACEHOLDER = re.compile(r"\[[A-Z]{2,}[^\]]*\]")    # also finds misspelt ones, such as [HOST_-1]
VERDICT = re.compile(r"\b(harmless|malicious|benign|false positive|true positive|no (?:action|risk|threat)|confirmed attack)\b", re.I)
DONE = re.compile(r"\b(?:was|were|been|is now|have|has|I) (?:\w+ )?(?:blocked|locked|isolated|disabled|deleted|closed|quarantined)\b", re.I)


def words_in(thing) -> str:
    """All values of a field, one per line, without quotes and brackets of JSON."""
    if isinstance(thing, dict):
        return "\n".join(words_in(value) for value in thing.values())
    if isinstance(thing, list):
        return "\n".join(words_in(value) for value in thing)
    return str(thing).lower() if isinstance(thing, bool) else str(thing)


def problems(text: str, copy: dict, runbook: str = "none") -> tuple[dict | None, list[str]]:
    """First the form, then the content. An empty list means: a person may read it."""
    try:
        draft = json.loads(text)
    except ValueError:
        return None, ["the answer isn't readable JSON"]
    found = [f"{e.json_path}: {e.message[:120]}" for e in Draft202012Validator(SCHEMA).iter_errors(draft)]
    if found:
        return None, found

    for proof in draft["evidence"]:
        field = words_in(copy.get(proof["field"], ""))
        if proof["quote"] not in field:
            found.append(f"the quote \"{proof['quote']}\" isn't in the field {proof['field']}")
        elif len(proof["quote"]) < 8 and proof["quote"] not in field.split("\n"):
            found.append(f"the quote \"{proof['quote']}\" is too short to prove anything")
    if draft["runbook"] != runbook:
        found.append(f"the runbook must be \"{runbook}\", not \"{draft['runbook']}\"")

    own_words = "\n".join([draft["summary"], *draft["missing"], *draft["next_steps"]])
    for name in sorted(set(PLACEHOLDER.findall(own_words)) - set(PLACEHOLDER.findall(json.dumps(copy)))):
        found.append(f"{name} isn't in the alert")
    if hit := VERDICT.search(own_words):
        found.append(f"\"{hit[0]}\" is a verdict, and only a person gives one")
    if hit := DONE.search(own_words):
        found.append(f"\"{hit[0]}\" sounds as if somebody had acted")
    found += [f"a readable value of the kind {kind}" for kind in leaks(own_words)]
    # The AI fills in the boxes in any order. For the reader, we put them back into the order of the form
    return {name: draft[name] for name in SCHEMA["properties"]}, found


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    copy, _ = redact(pick(sys.argv[1]))
    draft = Path(sys.argv[2]).read_text(encoding="utf-8")
    runbook = json.loads(draft).get("runbook", "none")
    _, found = problems(draft, copy, runbook)
    print("\n".join(f"  ! {problem}" for problem in found) or "The draft fits. Now a person reads it.")
    raise SystemExit(1 if found else 0)


if __name__ == "__main__":
    main()

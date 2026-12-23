"""One alert goes in, one checked draft comes out, or an honest "no draft" with the reason.

    bash tools/ai.sh triage.py payout-login-ok
"""

import hashlib
import json
import sys
from pathlib import Path

import local_ai
from draftcheck import problems
from redact import BOUNDARY, leaks, pick, redact
from screen import look

PROMPT = Path("ai/prompts/triage.md")
SCHEMA = json.loads(Path("schemas/ai-triage.schema.json").read_text(encoding="utf-8"))
LIMITS = BOUNDARY["limits"]


def shorter(thing):
    """No single value may fill the whole notepad."""
    if isinstance(thing, dict):
        return {key: shorter(value) for key, value in thing.items()}
    if isinstance(thing, list):
        return [shorter(value) for value in thing[:LIMITS["items"]]]
    return thing[:LIMITS["characters"]] if isinstance(thing, str) else thing


def messages(copy: dict) -> tuple[str, list[dict]]:
    """Our rules in one message, the data in another. Never mix the two."""
    head, rules = PROMPT.read_text(encoding="utf-8").split("\n---\n", 1)
    return head.removeprefix("version: "), [
        {"role": "system", "content": rules},
        {"role": "user", "content": json.dumps({"alert": copy}, ensure_ascii=False)},
    ]


def draft(alert: dict, ask=local_ai.ask) -> dict:
    """The whole way: may we, screen, cover, ask, check. At most two questions."""
    result = {"correlation_id": alert["correlation_id"], "status": "refused", "why": [], "draft": None, "tries": 0}

    if any(alert.get(label) in words for label, words in BOUNDARY["stop_if"].items()):
        return result | {"why": ["a red label: the AI isn't asked"]}
    # The detector looks at the original: the marker could cover a trick, and then nobody would know about it
    if rings := look(alert):
        return result | {"why": [f"somebody may be talking to the AI: {', '.join(rings)}"], "rings": rings}
    copy, marker = redact(alert)
    copy = shorter(copy)
    result["covered"] = dict(marker.count)
    result["prompt"], talk = messages(copy)
    if open_values := leaks(talk[1]["content"]):
        return result | {"why": [f"still readable after covering: {', '.join(open_values)}"]}
    result["asked_sha256"] = hashlib.sha256(json.dumps(talk).encode()).hexdigest()

    result["seconds"] = 0
    for result["tries"] in (1, 2):
        try:
            answer = ask(talk, SCHEMA, LIMITS["answer_tokens"])
        except local_ai.AiProblem as problem:
            return result | {"why": [str(problem)]}
        result["seconds"] = round(result["seconds"] + answer["seconds"], 1)
        result["tokens_in"], result["tokens_out"] = answer["tokens_in"], answer["tokens_out"]
        paper, found = problems(answer["text"], copy)
        if not found:
            return result | {"status": "drafted", "draft": paper}
        talk += [
            {"role": "assistant", "content": answer["text"]},
            {"role": "user", "content": "This doesn't fit:\n- " + "\n- ".join(found) + "\nWrite the whole answer again."},
        ]
    return result | {"why": found}


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    result = draft(pick(sys.argv[1]))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

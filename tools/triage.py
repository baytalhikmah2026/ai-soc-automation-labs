"""One alert goes in, one draft comes out, or an honest "no draft" with the reason.

    bash tools/ai.sh triage.py payout-login-ok
"""

import hashlib
import json
import sys
from pathlib import Path

import local_ai
from redact import BOUNDARY, leaks, pick, redact

PROMPT = Path("ai/prompts/triage.md")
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
    """The whole way: may we, cover, look again, ask."""
    result = {"correlation_id": alert["correlation_id"], "status": "refused", "why": [], "draft": None}

    if any(alert.get(label) in words for label, words in BOUNDARY["stop_if"].items()):
        return result | {"why": ["a red label: the AI isn't asked"]}
    copy, marker = redact(alert)
    copy = shorter(copy)
    result["covered"] = dict(marker.count)
    result["prompt"], talk = messages(copy)
    if open_values := leaks(talk[1]["content"]):
        return result | {"why": [f"still readable after covering: {', '.join(open_values)}"]}
    result["asked_sha256"] = hashlib.sha256(json.dumps(talk).encode()).hexdigest()

    try:
        answer = ask(talk, None, LIMITS["answer_tokens"])
    except local_ai.AiProblem as problem:
        return result | {"why": [str(problem)]}
    return result | {"status": "drafted", "draft": answer["text"], "seconds": answer["seconds"],
                     "tokens_in": answer["tokens_in"], "tokens_out": answer["tokens_out"]}


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    result = draft(pick(sys.argv[1]))
    if not result["draft"]:
        raise SystemExit("No draft: " + "; ".join(result["why"]))
    print(result["draft"])
    print(f"\n({result['prompt']}, {result['tokens_in']} tokens in, {result['tokens_out']} out, {result['seconds']} seconds)")


if __name__ == "__main__":
    main()

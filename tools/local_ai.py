"""One question to our own AI model, and an honest answer: what it said, and whether it could finish.

    bash tools/ai.sh local_ai.py "What is a pension fund? Two sentences."
"""

import json
import os
import sys
import urllib.error
import urllib.request

ADDRESS = "http://ollama:11434/api/chat"
WINDOW = 4096    # the model's notepad, in tokens: question and answer together


class AiProblem(Exception):
    """No usable answer. The text says why, in words that a person understands."""


def ask(messages: list[dict], form: dict | None = None, longest: int = 700) -> dict:
    question = {
        "model": os.environ["OLLAMA_MODEL"],
        "messages": messages,
        "stream": False,      # one complete answer instead of many small pieces
        "truncate": False,    # too long? Then say so, and don't cut off our rules in secret
        "shift": False,
        "options": {"temperature": 0, "seed": 7, "num_ctx": WINDOW, "num_predict": longest},
    }
    if form:
        question["format"] = form
    request = urllib.request.Request(ADDRESS, json.dumps(question).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=1800) as response:
            answer = json.load(response)
    except urllib.error.HTTPError as error:
        raise AiProblem(f"the AI refused ({error.code}): {json.load(error).get('error', 'no reason')}") from None
    except OSError as error:
        raise AiProblem(f"the AI can't be reached: {error}") from None
    if answer["done_reason"] != "stop":
        raise AiProblem(f"the answer was cut off after {answer['eval_count']} tokens")
    return {
        "text": answer["message"]["content"],
        "tokens_in": answer["prompt_eval_count"],
        "tokens_out": answer["eval_count"],
        "seconds": round(answer["total_duration"] / 1e9, 1),
    }


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    try:
        answer = ask([{"role": "user", "content": sys.argv[1]}])
    except AiProblem as problem:
        raise SystemExit(f"No answer: {problem}") from None
    print(answer["text"])
    print(f"\n({answer['tokens_in']} tokens in, {answer['tokens_out']} out, {answer['seconds']} seconds)")


if __name__ == "__main__":
    main()

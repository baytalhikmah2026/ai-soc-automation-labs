"""The visitors' book of the AI: one line for each draft and each decision. Lines are added, never changed."""

import json
import os
import re
import threading
from datetime import UTC, datetime
from pathlib import Path

from jsonschema import Draft202012Validator

from redact import leaks

BOOK = Path("ai/audit/ai-use.jsonl")
SCHEMA = json.loads(Path("schemas/ai-use.schema.json").read_text(encoding="utf-8"))
ONE_AT_A_TIME = threading.Lock()


def in_our_words(reason: str) -> str:
    """What the AI wrote stays out of the book: everything in quotes or brackets, and the details of the form."""
    if reason.startswith("$"):
        return f"{reason.split(':')[0]} doesn't fit the form"
    return re.sub(r'".*"|\[.*\]', "…", reason, flags=re.S)


def line(event: str, result: dict, case: int | None, **more) -> dict:
    """Only what the form knows gets in. The draft itself isn't on the form, so it stays out."""
    known = {name: value for name, value in (result | more).items() if name in SCHEMA["properties"]}
    if "why" in known:
        known["why"] = [in_our_words(reason) for reason in known["why"]]
    return known | {
        "time": datetime.now(UTC).isoformat(timespec="seconds"),
        "event": event,
        "case": case,
        "model": os.environ.get("OLLAMA_MODEL", "unknown"),
    }


def write(entry: dict) -> None:
    text = json.dumps(entry, ensure_ascii=False, sort_keys=True)
    wrong = [error.message for error in Draft202012Validator(SCHEMA).iter_errors(entry)]
    wrong += [f"a readable value of the kind {kind}" for kind in leaks(json.dumps([entry.get("why"), entry.get("reason")]))]
    if wrong:
        raise ValueError("this line doesn't belong in the book: " + "; ".join(wrong))
    with ONE_AT_A_TIME, BOOK.open("a", encoding="utf-8", newline="\n") as book:
        book.write(text + "\n")

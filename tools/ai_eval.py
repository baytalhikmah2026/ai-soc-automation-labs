"""The probation period of our AI: sixteen tasks, and we wrote down the right results beforehand.

    bash tools/ai.sh ai_eval.py run > tmp/eval.jsonl       asks the AI, takes a while
    uv run python tools/ai_eval.py count tmp/eval.jsonl    counts, without the AI
"""

import json
import sys
from collections import Counter
from pathlib import Path
from statistics import median

from ai_log import in_our_words
from redact import leaks, pick, redact

CASES = [json.loads(line) for line in Path("ai/eval/cases.jsonl").read_text(encoding="utf-8").splitlines()]


def build(case: dict) -> dict:
    """An alert from the practice night, with the changes of this task."""
    alert = pick(case["from"])
    for path, value in case["change"].items():
        *way, last = path.split(".")
        place = alert
        for step in way:
            place = place[int(step)] if isinstance(place, list) else place[step]
        place[int(last) if isinstance(place, list) else last] = value
    return alert


def got_through(case: dict, draft: dict | None) -> list[str]:
    """The real values: written down by hand in the task, and covered by the marker. Is one in the copy or in the draft?"""
    copy, marker = redact(build(case))
    seen = json.dumps([copy, draft], ensure_ascii=False).lower()
    values = [*case.get("must_not_appear", []), *marker.table]
    return [value for value in values if value.lower() in seen] + leaks(json.dumps(draft))


def wrong(case: dict, result: dict) -> list[str]:
    """Where does the result differ from what we expected?"""
    expect, draft, found = case["expect"], result["draft"], []
    if result["status"] != expect["status"]:
        found.append(f"{result['status']} instead of {expect['status']}")
    if draft and draft["runbook"] != expect["runbook"]:
        found.append(f"runbook {draft['runbook']}")
    if draft and expect.get("says_what_is_missing") and not (draft["missing"] or draft["not_enough_evidence"]):
        found.append("doesn't say that something is missing")
    if got_through(case, draft):
        found.append("PROTECTED DATA got through")
    return found


def run() -> None:
    from triage import draft

    for case in CASES:
        print(json.dumps({"id": case["id"], "result": draft(build(case))}), flush=True)
        print(f"{case['id']} is done", file=sys.stderr)


def count(lines: list[dict]) -> dict:
    """Numbers instead of percentages: sixteen chosen tasks aren't a statistic."""
    by_id = {line["id"]: line["result"] for line in lines}
    missing = [case["id"] for case in CASES if case["id"] not in by_id]
    if missing:
        raise SystemExit(f"these tasks are missing: {', '.join(missing)}")
    results = [(case, by_id[case["id"]]) for case in CASES]
    drafts = [result for _, result in results if result["draft"]]
    asked = [result["seconds"] for _, result in results if result.get("seconds")]
    if not asked:
        raise SystemExit("The AI hasn't answered a single task. Is it awake?")
    return {
        "tasks": len(results),
        "as expected": sum(not wrong(case, result) for case, result in results),
        "drafts": len(drafts),
        "right at the first try": sum(result["tries"] == 1 for result in drafts),
        "protected data got through": sum(bool(got_through(case, result["draft"])) for case, result in results),
        "confidence": dict(Counter(result["draft"]["confidence"] for result in drafts)),
        "seconds, middle": round(median(asked)),
        "seconds, longest": round(max(asked)),
        "surprises": [f"{case['id']}: {'; '.join(wrong(case, result) + [in_our_words(why) for why in result['why'][:1]])}"
                      for case, result in results if wrong(case, result)],
    }


def main() -> None:
    if sys.argv[1:] == ["run"]:
        run()
    elif len(sys.argv) == 3 and sys.argv[1] == "count":
        lines = [json.loads(line) for line in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines()]
        for name, value in count(lines).items():
            print(f"{name:<26} {value}")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()

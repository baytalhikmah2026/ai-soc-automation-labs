"""The strict quizmaster: does every rule still ring, and does it stay quiet when it should?

    uv run python tools/detect.py                          every file in detections/tests/
    uv run python tools/detect.py detections/tests/payout.txt
"""

import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from urllib.error import URLError

from logtest import ask, call, get_pass


@dataclass
class Case:
    name: str
    needs: str = ""
    silent: list[str] = field(default_factory=list)
    lines: list[tuple[dict, str]] = field(default_factory=list)


def expectation(text: str) -> dict:
    """"100101:7 srcip=203.0.113.45" becomes rule 100101, level 7 and one field."""
    rule, *fields = text.split()
    number, level = rule.split(":")
    return {"rule": number, "level": level} | dict(pair.split("=", 1) for pair in fields)


def read(text: str) -> tuple[list[Case], dict[str, str]]:
    """The cases of one file, and the rules that can't be asked here, each with its reason."""
    cases, untested, needs = [], {}, ""
    for row in text.splitlines():
        if row.startswith("== "):
            cases.append(Case(row[3:], needs))
        elif row.startswith("needs: "):
            needs = row[7:]
        elif row.startswith("untested: "):
            number, reason = row[10:].split(" ", 1)
            untested[number] = reason
        elif row.startswith("silent: "):
            cases[-1].silent = row[8:].split()
        elif row.strip():
            expected, line = row.split(" | ", 1)
            cases[-1].lines.append((expectation(expected), line))
    return cases, untested


def play(case: Case, login: str) -> list[str]:
    """One case, one session of its own: what happened in another case doesn't count here."""
    session, wrong = None, []
    for number, (expected, line) in enumerate(case.lines, start=1):
        data, session = ask(login, line, session)
        rule = data["output"].get("rule", {})
        got = {"rule": rule.get("id", "none"), "level": str(rule.get("level", 0))} | data["output"].get("data", {})
        wrong += [f"line {number}: {name} should be {value}, but it's {got.get(name, 'missing')}"
                  for name, value in expected.items() if got.get(name) != value]
        if got["rule"] in case.silent:
            wrong.append(f"line {number}: {got['rule']} should be silent here")
    call("DELETE", f"/logtest/sessions/{session}", login)
    return wrong


def main() -> None:
    files = [Path(name) for name in sys.argv[1:]] or sorted(Path("detections/tests").glob("*.txt"))
    cases = [case for file in files for case in read(file.read_text(encoding="utf-8"))[0]]
    ready = [case for case in cases if not case.needs or Path(case.needs).exists()]
    for case in cases:
        if case not in ready:
            print(f"skipped  {case.name}: {case.needs} isn't there")
    try:
        login, bad = get_pass(), 0
    except URLError as error:
        raise SystemExit(f"Wazuh didn't let us in ({error}). Nobody knows whether the detections ring until it does.") from None
    with ThreadPoolExecutor(max_workers=2) as two:    # more at once, and Wazuh loses its patience
        for case, wrong in zip(ready, two.map(lambda case: play(case, login), ready)):
            print(f"{'WRONG' if wrong else 'ok':<8} {case.name}", *wrong, sep="\n           ", flush=True)
            bad += bool(wrong)
    print(f"{len(cases)} cases: {len(ready) - bad} ok, {bad} wrong, {len(cases) - len(ready)} skipped")
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()

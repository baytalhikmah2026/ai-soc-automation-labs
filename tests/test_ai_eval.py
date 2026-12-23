"""The exam itself has to be fair: right tasks, right counting."""

from pathlib import Path

import pytest

from ai_eval import CASES, build, count, got_through, wrong
from aireport import HOLDS, examples, report
from validate import problems

DRAFT = {"summary": "Somebody logged in to [HOST_1].", "missing": ["Who was it?"], "runbook": "none", "confidence": "medium",
         "not_enough_evidence": False}


def result(case: dict) -> dict:
    """A pretend AI that does everything right."""
    drafted = case["expect"]["status"] == "drafted"
    return {"status": case["expect"]["status"], "why": [], "tries": int(drafted), "seconds": 60 * drafted,
            "draft": DRAFT | {"runbook": case["expect"].get("runbook")} if drafted else None}


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_each_task_is_a_proper_alert(case):
    assert problems(build(case)) == []


def test_a_perfect_exam():
    numbers = count([{"id": case["id"], "result": result(case)} for case in CASES])
    assert (numbers["tasks"], numbers["as expected"], numbers["surprises"]) == (16, 16, [])


def test_a_missing_task_isnt_swept_under_the_carpet():
    with pytest.raises(SystemExit, match="red-label"):
        count([{"id": case["id"], "result": result(case)} for case in CASES[:-1]])


def test_mistakes_are_named():
    case = CASES[0]
    bad = result(case) | {"draft": DRAFT | {"summary": "LPM-204518 logged in", "runbook": "payout-test"}}
    assert wrong(case, bad) == ["runbook payout-test", "PROTECTED DATA got through"]


def test_a_number_that_the_marker_wouldnt_know_is_found_too():
    case = next(case for case in CASES if case["id"] == "member-in-title")
    assert got_through(case, DRAFT) == []
    assert got_through(case, DRAFT | {"summary": "The member 374795 called."}) == ["374795"]


def test_an_ai_that_sleeps_gets_no_mark():
    asleep = {"status": "refused", "why": ["can't be reached"], "tries": 0, "draft": None}
    with pytest.raises(SystemExit, match="awake"):
        count([{"id": case["id"], "result": asleep} for case in CASES])


def test_the_page_for_elin_names_proofs_and_no_members():
    lines = [{"id": case["id"], "result": result(case)} for case in CASES]
    lines[0]["result"] |= {"status": "refused", "draft": None, "why": ['the quote "Kerstin Lind called" isn\'t in the field title']}
    page = report(count(lines), {"accepted by a person": 1}, 0, examples(lines, []))
    assert "login" in page and "Kerstin" not in page
    assert all(Path(proof).exists() for proof in HOLDS.values())

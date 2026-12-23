"""The visitors' book: complete enough to follow, and without anything that belongs to a member."""

import json

import pytest

import ai_log

RESULT = {"correlation_id": "LQ-20261118-0165", "status": "drafted", "prompt": "triage-v3", "runbook": "failed-login",
          "covered": {"MEMBER": 1}, "tries": 1, "seconds": 41.5, "why": [], "draft": {"summary": "secret text"}}


@pytest.fixture(autouse=True)
def book(tmp_path, monkeypatch):
    monkeypatch.setattr(ai_log, "BOOK", tmp_path / "book.jsonl")
    return ai_log.BOOK


def test_a_draft_leaves_a_line_but_not_its_text(book):
    ai_log.write(ai_log.line("drafted", RESULT, 63))
    entry = json.loads(book.read_text(encoding="utf-8"))
    assert (entry["event"], entry["case"], entry["covered"]) == ("drafted", 63, {"MEMBER": 1})
    assert "secret text" not in book.read_text(encoding="utf-8")


def test_lines_are_added_never_replaced(book):
    ai_log.write(ai_log.line("drafted", RESULT, 63))
    ai_log.write(ai_log.line("approved", RESULT, 63, reviewer="tomas", reason=""))
    assert len(book.read_text(encoding="utf-8").splitlines()) == 2


def test_a_member_number_is_refused(book):
    with pytest.raises(ValueError, match="MEMBER"):
        ai_log.write(ai_log.line("rejected", RESULT, 63, reviewer="maja", reason="LPM-204518 called"))
    assert not book.exists()


@pytest.mark.parametrize("why", [
    'the quote "Kerstin Lind, LPM-204518, called" isn\'t in the field title',
    "[HOST Kerstin Lind] isn't in the alert",
    "$.summary: 'Kerstin Lind called and called' is too long",
])
def test_a_refusal_gets_its_line_without_the_words_of_the_ai(book, why):
    ai_log.write(ai_log.line("refused", RESULT | {"status": "refused", "why": [why]}, 63))
    assert "Kerstin" not in book.read_text(encoding="utf-8")


def test_an_unknown_reviewer_is_refused():
    with pytest.raises(ValueError):
        ai_log.write(ai_log.line("approved", RESULT, 63, reviewer="priya", reason=""))

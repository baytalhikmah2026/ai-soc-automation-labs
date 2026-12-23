"""How bad, and how sure? The answers must be sensible, and always have the same form."""
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from lq_judge import judge
from lq_lookup import read_book

BOOK = read_book()
FORM = Draft202012Validator(json.loads(Path("schemas/reputation.schema.json").read_text(encoding="utf-8")))


@pytest.mark.parametrize("address, score, confidence", [
    ("203.0.113.45", 90, "high"),     # the attacker
    ("203.0.113.200", 40, "low"),     # the same block of addresses
    ("198.51.100.77", 10, "medium"),  # a member's connection
    ("192.0.2.10", 0, "high"),        # our own server
    ("10.20.30.40", None, "none"),     # never seen
])
def test_how_bad_and_how_sure(address, score, confidence):
    answer = judge(address, BOOK)
    assert (answer["score"], answer["confidence"]) == (score, confidence)
    FORM.validate(answer)


def test_unknown_isnt_the_same_as_harmless():
    assert judge("10.20.30.40", BOOK)["score"] != judge("192.0.2.10", BOOK)["score"]


def test_every_answer_says_how_old_the_book_is():
    assert "The book is from 2026-11-20" in judge("10.20.30.40", BOOK)["limits"]

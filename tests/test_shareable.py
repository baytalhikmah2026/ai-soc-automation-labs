"""A note for a partner is about the attacker. Never about us."""

import pytest

from shareable import CASE, day, problems, re, told

CLEAN = {"info": "Fake member portal", "Attribute": [
    {"id": "7", "type": "domain", "comment": "The fake form behind the link", "first_seen": "2026-12-01T00:00:00+00:00"}]}


def with_note(**change) -> dict:
    return {**CLEAN, "Attribute": [{**CLEAN["Attribute"][0], **change}]}


def test_a_note_about_the_attacker_may_go():
    assert problems(CLEAN) == []


@pytest.mark.parametrize(("text", "what"), [
    ("Candidate from case 53: Fake member portal", "a case number"),
    ("Guessed passwords on our payout server, then got in", "what happened to us"),
    ("Found in a mail that a member forwarded", "what happened to us"),
    ("Tried svc-payout first", "one of our accounts"),
    ("Hit payout-01 at night", "one of our machines"),
    ("Sender, reported by Nordvik", "who told us"),
])
def test_what_gives_us_away(text, what):
    assert what in told(text)


def test_the_minute_is_noticed_and_becomes_a_day():
    assert problems(with_note(first_seen="2026-10-23T05:13:25+00:00")) == ["note 7 (domain): the exact time, in first_seen"]
    assert day("2026-10-23T05:13:25+00:00") == "2026-10-23T00:00:00+00:00"


def test_the_title_keeps_its_meaning_without_the_number():
    assert re.sub(CASE, "", "Candidate from case 53: Fake member portal") == "Fake member portal"

"""A report goes into Git and to other people. Protected facts must never be in it."""

import pytest

from casereport import clean, shown


def test_ordinary_fact_is_shown():
    assert shown({"data": "203.0.113.45", "tlp": 2, "pap": 2}) == "`203.0.113.45`"


@pytest.mark.parametrize(("tlp", "pap"), [(3, 3), (3, 2), (2, 3)])
def test_protected_fact_stays_in_the_case(tlp, pap):
    assert "LPM-374795" not in shown({"data": "LPM-374795", "tlp": tlp, "pap": pap})


def test_number_in_a_note_is_covered():
    note = "Called LPM-374795, the account LQ-ACC-1001 is safe."
    assert clean(note) == "Called (protected number), the account (protected number) is safe."

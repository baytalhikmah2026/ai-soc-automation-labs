"""Nothing that belongs to a member or to us may pass the gate."""

import pytest

from promote import candidate, complaints, gate, ours

GOOD = {"dataType": "domain", "data": "lindqvist-members.test", "tlp": 2, "pap": 2, "tags": [], "ioc": True, "startDate": 1794953109000}
WHY = "Fake member portal, found in a mail"


def test_a_marked_domain_may_go():
    assert gate(GOOD) is None


@pytest.mark.parametrize("change", [
    {"dataType": "other", "data": "LPM-204518"},       # an account, even with a mild label
    {"dataType": "hostname", "data": "portal-01"},
    {"tlp": 3},
    {"pap": 3},
    {"tags": ["member-data"]},
    {"data": "192.0.2.10", "dataType": "ip"},          # ours
    {"data": "mail.lindqvist.test"},                   # ours
    {"ioc": False},                                    # nobody has looked at it
])
def test_everything_else_stays_here(change):
    assert gate(GOOD | change)


def test_lookalikes_are_not_ours():
    assert not ours("lindqvist-payout.test")
    assert not ours("https://lindqvist.test.evil.test/login")
    assert ours("https://portal.lindqvist.test:8443/login")
    assert ours("http://192.0.2.10/login")


def test_known_values_become_a_sighting():
    plan = candidate(7, [GOOD], {GOOD["data"]}, "high", WHY)
    assert plan["indicators"] == []
    assert plan["seen_again"] == [GOOD["data"]]


def test_held_back_values_are_never_named():
    plan = candidate(7, [GOOD, GOOD | {"dataType": "other", "data": "LPM-204518"}], set(), "high", WHY)
    assert complaints(plan) == []
    assert "LPM-204518" not in str(plan)
    assert plan["indicators"][0]["last_seen"] == "2026-11-17T22:05:09+00:00"


def test_a_member_number_in_the_reason_is_refused():
    plan = candidate(7, [GOOD], set(), "high", "Member LPM-204518 sent us this mail")
    assert complaints(plan) == ["reason: too short, or a member's number is in it"]


def test_a_member_number_in_a_link_is_refused():
    link = GOOD | {"dataType": "url", "data": "https://lindqvist-members.test/confirm?member=LPM-204518"}
    assert len(complaints(candidate(7, [link], set(), "high", WHY))) == 1

"""Only what's released, fresh and not ours may set off an alarm."""

import pytest

from watchlist import RELEASED, line, lists, refusal

GOOD = {
    "type": "domain", "value": "lindqvist-payout.test", "event_id": "2", "to_ids": True,
    "Tag": [{"name": "tlp:amber"}, {"name": RELEASED}], "decay_score": [{"score": 94}],
}


def test_a_released_domain_is_on_the_list():
    assert lists([GOOD])["misp-domain"] == ["lindqvist-payout.test:event-2"]


@pytest.mark.parametrize("change", [
    {"Tag": [{"name": 'workflow:state="draft"'}]},
    {"to_ids": False},
    {"decay_score": [{"score": 29.9}]},
    {"value": "portal.lindqvist.test"},
    {"value": 'evil.test"\nportal-02'},
])
def test_everything_else_is_left_out(change):
    assert refusal(GOOD | change)
    assert lists([GOOD | change])["misp-domain"] == []


def test_a_link_gets_quotes():
    link = GOOD | {"type": "url", "value": "https://lindqvist-payout.test/confirm"}
    assert line(link) == '"https://lindqvist-payout.test/confirm":event-2'


def test_two_notes_about_the_same_thing_give_one_line():
    assert len(lists([GOOD, GOOD | {"event_id": "7"}])["misp-domain"]) == 1

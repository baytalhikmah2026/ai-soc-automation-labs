"""One list of people, and everything else has to agree with it."""

import json
from pathlib import Path

import pytest

import blocklist
from redact import BOUNDARY
from rights import LIST, differences, table

EXPECTED = {"maja": ["maja", "boss"], "tomas": ["tomas", "reader"]}


@pytest.mark.parametrize(("real", "says"), [
    ({"maja": "boss", "tomas": "reader"}, []),
    ({"maja": "boss", "tomas": "reader", "test2": "boss"}, ["test2 has a key (boss), but isn't on our list"]),
    ({"maja": "boss"}, ["tomas is on our list, but has no key"]),
    ({"maja": "boss", "tomas": "boss"}, ["tomas should be reader, but is boss"]),
])
def test_every_difference_gets_a_sentence(real, says):
    assert differences(EXPECTED, real) == says


def test_the_page_shows_the_same_as_the_list():
    assert table() in Path("docs/rbac-matrix.md").read_text(encoding="utf-8")


def test_everybody_with_a_key_is_somebody():
    assert {owner for desk in LIST["desks"].values() for owner, _ in desk.values()} <= set(LIST["people"])


def test_the_other_lists_agree():
    assert set(BOUNDARY["reviewers"]) == set(LIST["reviewers"])
    assert set(LIST["approvers"]) == blocklist.APPROVERS
    cti = json.loads(Path("cti/people.json").read_text(encoding="utf-8"))["people"]
    assert {one["email"]: one["role"] for one in cti}.items() <= {k: v[1] for k, v in LIST["desks"]["MISP"].items()}.items()


def test_whoever_reviews_a_draft_has_a_login_of_their_own_in_n8n():
    owners = [owner for owner, _ in LIST["desks"]["n8n"].values()]
    assert all(owners.count(name) == 1 for name in LIST["reviewers"])

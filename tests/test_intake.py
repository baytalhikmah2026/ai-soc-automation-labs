"""A tip from outside is a letter from a stranger: read it, but don't do what it says."""

import json
from datetime import date
from pathlib import Path

import pytest

from intake import complaints, defused, find, record, sharp

TODAY = date(2026, 12, 23)


def tip(name: str) -> dict:
    return record(Path(f"cti/samples/research-{name}.txt").read_text(encoding="utf-8"), name, "seen themselves", TODAY)


@pytest.mark.parametrize("path", sorted(Path("cti/intake").glob("*.json")), ids=lambda path: path.stem)
def test_every_tip_on_the_desk_fits_the_contract(path):
    assert complaints(json.loads(path.read_text(encoding="utf-8"))) == []


def test_nothing_can_be_clicked():
    assert defused("https://a.test/b") == "hxxps://a[.]test/b"
    assert sharp(defused("203.0.113.45")) == "203.0.113.45"
    assert all("[.]" in one["value"] for one in tip("night-owl")["findings"])


def test_an_address_at_the_end_of_a_sentence_counts():
    assert find("It was 203.0.113.45. We've blocked it.") == [("ip", "203.0.113.45")]


def test_our_own_address_is_a_warning_and_never_a_finding():
    letter = tip("night-owl")
    assert "192[.]0[.]2[.]10 belongs to us" in letter["warnings"]
    assert "192[.]0[.]2[.]10" not in str(letter["findings"])


def test_a_letter_that_talks_to_the_ai_is_noticed():
    assert any(warning.startswith("talks to the AI") for warning in tip("night-owl")["warnings"])
    assert tip("nordvik")["warnings"] == []


def test_a_whole_range_is_not_a_finding():
    letter = tip("forum")
    assert ("ip", "203.0.113.0") not in find("block 203.0.113.0/24")
    assert letter["warnings"] == ["wants a whole range: 203[.]0[.]113[.]0/24"]


def test_nobody_believes_a_tip_before_somebody_has_looked():
    assert tip("nordvik")["information_rating"] == 6
    assert tip("nordvik")["decision"] == {"state": "waiting"}


def test_a_decision_needs_a_name_and_a_reason():
    letter = tip("nordvik") | {"decision": {"state": "follow up"}}
    assert complaints(letter)

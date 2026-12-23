"""The label on a note and its reach must agree."""

import json
from pathlib import Path

import pytest

from labelcheck import problems

LABELS = json.loads(Path("cti/labels.json").read_text(encoding="utf-8"))


def event(distribution, *tags):
    return {"distribution": distribution, "Tag": [{"name": tag} for tag in tags]}


@pytest.mark.parametrize(
    ("distribution", "tags"),
    [("0", ["tlp:red", "PAP:RED"]), ("0", ["tlp:amber", "PAP:GREEN"]), ("4", ["tlp:amber", "PAP:GREEN"]), ("4", ["tlp:clear", "PAP:CLEAR"])],
)
def test_fits(distribution, tags):
    assert problems(event(distribution, *tags), LABELS) == []


@pytest.mark.parametrize("tlp", ["tlp:red", "tlp:amber+strict"])
def test_secret_note_in_the_group(tlp):
    assert problems(event("4", tlp, "PAP:RED"), LABELS) == [f"{tlp} doesn't fit the reach: this event goes to the sharing group"]


def test_nothing_goes_to_everybody():
    assert len(problems(event("1", "tlp:clear", "PAP:CLEAR"), LABELS)) == 1


def test_no_label_is_a_problem():
    assert problems(event("0"), LABELS) == ["TLP: needs exactly one label, has 0", "PAP: needs exactly one label, has 0"]


def test_two_colours_are_a_problem():
    assert "TLP: needs exactly one label, has 2" in problems(event("0", "tlp:green", "tlp:red", "PAP:RED"), LABELS)


def test_old_word_is_a_problem():
    assert "TLP: tlp:white isn't one of our labels" in problems(event("0", "tlp:white", "PAP:CLEAR"), LABELS)

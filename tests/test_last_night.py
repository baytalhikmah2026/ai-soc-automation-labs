"""The last night has to be new, and the first one has to stay as it was."""

import hashlib
import json
from pathlib import Path

import pytest

from alertgen import Plot, night, surprise
from envelope import compare


def test_the_first_night_hasnt_moved_by_a_single_letter(tmp_path):
    night(101, Plot(), tmp_path)
    text = (tmp_path / "alert-day-v1.jsonl").read_bytes()
    assert hashlib.sha256(text).hexdigest() == json.loads(Path("data/alert-day/manifest.json").read_text(encoding="utf-8"))["sha256"]


@pytest.mark.parametrize("number", range(1, 40))
def test_a_surprise_is_really_one_and_stays_in_the_practice_range(number):
    old, new = Plot(), surprise(number)
    assert new.intruder.startswith("203.0.113.") and new.intruder != old.intruder
    assert new.account != old.account and new.begins != old.begins
    assert new == surprise(number)    # the same number, the same night


def test_the_envelope_doesnt_give_the_answer_away():
    truth = {"address": "203.0.113.200", "account": "svc-print", "time": "01:23"}
    lines = compare({"address": "203.0.113.45", "account": "svc-print", "time": "02:17"}, truth)
    assert lines[1].endswith("right") and not any("203.0.113.200" in line or "01:23" in line for line in lines)

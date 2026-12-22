"""Does the front desk accept the good alerts and refuse the bad ones?"""

import json
from pathlib import Path

import pytest
from validate import problems, read_alerts

SAMPLES = Path("data/samples")


def load(name: str) -> dict:
    return json.loads((SAMPLES / f"{name}.json").read_text(encoding="utf-8"))


def test_good_sample_fits():
    assert problems(load("payout-test")) == []


@pytest.mark.parametrize(
    ("name", "clue"),
    [("bad-time", "date-time"), ("bad-address", "not-an-address"), ("bad-extra-field", "member_name")],
)
def test_bad_sample_is_refused(name, clue):
    assert any(clue in reason for reason in problems(load(name)))


def test_alert_day_loses_only_the_damaged_ones():
    manifest = json.loads(Path("data/alert-day/manifest.json").read_text(encoding="utf-8"))
    results = read_alerts(Path("data/alert-day/alert-day-v1.jsonl"))
    refused = [label for label, _, why in results if why]
    assert sorted(refused) == manifest["damaged"]

import json
from pathlib import Path

from checker import check


def test_good_alert_gets_200():
    status, answer = check(Path("data/samples/payout-test.json").read_bytes())
    assert (status, answer["problems"]) == (200, [])


def test_bad_alert_gets_422_and_a_reason():
    status, answer = check(Path("data/samples/bad-time.json").read_bytes())
    assert status == 422
    assert "$.timestamp" in answer["problems"][0]


def test_garbage_gets_400():
    status, answer = check(b"not an alert")
    assert (status, answer["valid"]) == (400, False)

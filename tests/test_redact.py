"""Nothing about a member may get past the black marker, and the meaning has to stay."""

import json
from pathlib import Path

import pytest

from redact import Marker, leaks, pick, redact, restore

SAMPLES = [json.loads(line) for line in Path("ai/samples/redaction.jsonl").read_text(encoding="utf-8").splitlines()]
ALERTS = [json.loads(line) for line in Path("data/alert-day/alert-day-v1.jsonl").read_text(encoding="utf-8").splitlines()
          if line.startswith('{"schema_version": "1.0"') and line.endswith("}")]


@pytest.mark.parametrize("sample", SAMPLES, ids=lambda sample: sample["gone"][0])
def test_the_practice_lines(sample):
    text = Marker().text(sample["text"])
    assert not [word for word in sample["gone"] if word in text]
    assert sample["stays"] in text


def test_the_whole_night_is_clean():
    copies = [json.dumps(redact(alert)[0]) for alert in ALERTS if "asset" in alert]
    assert len(copies) > 390
    assert not [copy for copy in copies if leaks(copy)]


def test_same_value_same_placeholder():
    assert Marker().text("192.0.2.30 calls, 192.0.2.10 answers, 192.0.2.30 hangs up") \
        == "[ADDRESS_1] calls, [ADDRESS_2] answers, [ADDRESS_1] hangs up"


def test_the_meaning_stays():
    copy, _ = redact(pick("payout-login-ok"))
    assert copy["observables"][0] == {
        "type": "ip", "value": "[ADDRESS_1]", "role": "source", "about": "an address outside our house"}


def test_only_one_address_so_that_nobody_mixes_them_up():
    copy, _ = redact(pick("payout-login-ok"))
    assert copy["asset"] == {"name": "[HOST_1]", "about": "payout server"}


def test_an_unknown_account_is_covered_too():
    alert = pick("payout-login-ok")
    alert["observables"][1]["value"] = "anna-lindgren"
    copy, _ = redact(alert)
    assert copy["observables"][1]["value"] == "[ACCOUNT_1]"


def test_half_a_known_account_is_covered_completely():
    alert = pick("payout-login-ok")
    alert["observables"][1]["value"] = "anna.lindgren LPM-204518"
    copy, _ = redact(alert)
    assert copy["observables"][1]["value"] == "[ACCOUNT_1]"


def test_forbidden_fields_are_not_even_there():
    assert "raw" not in redact(pick("member-login-failed"))[0]


def test_members_stay_covered_on_the_way_back():
    text = restore(pick("member-login-failed"), "[MEMBER_1] tried it from [ADDRESS_1] on [HOST_1]")
    assert text.startswith("[MEMBER_1] tried it from 198.51.100.145 on portal-01")


def test_a_link_stays_covered_because_a_member_could_be_in_it():
    alert = pick("payout-login-ok")
    alert["observables"].append({"type": "url", "value": "https://portal.lindqvist.test/form?member=LPM-204518"})
    assert restore(alert, "Somebody opened [LINK_1]") == "Somebody opened [LINK_1]"

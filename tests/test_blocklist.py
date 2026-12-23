"""The ten drills from the plan, and a few things that only show over time."""
import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from blocklist import Blocklist, verdict

DRILLS = json.loads(Path("docs/responders/lab-blocklist-drills.json").read_text(encoding="utf-8"))
NOW = datetime(2026, 11, 24, 3, 0, tzinfo=UTC)
YES = {"result": {"allow": True, "reasons": []}, "decision_id": "42"}


def rules(action: str, request: dict) -> dict:
    """Stands in for the real rules. Whether those are right, tools/policy.sh checks with the same ten drills."""
    drill = next(one for one in DRILLS if (one["do"], one["request"]) == (action, request))
    return {"result": {"allow": drill["expect"] != "refused", "reasons": ["the rules say so"]}, "decision_id": "42"}


def test_all_drills_end_as_planned(tmp_path):
    blocklist = Blocklist(tmp_path, rules)
    for drill in DRILLS:
        answer = blocklist.handle(drill["do"], drill["request"], NOW)
        assert answer["result"] == drill["expect"], drill["drill"]
    assert blocklist.read() == {}


def test_the_audit_remembers_every_drill_even_the_refused_ones(tmp_path):
    blocklist = Blocklist(tmp_path, rules)
    for drill in DRILLS:
        blocklist.handle(drill["do"], drill["request"], NOW)
    lines = [json.loads(line) for line in blocklist.audit.read_text(encoding="utf-8").splitlines()]
    assert [line["result"] for line in lines] == [drill["expect"] for drill in DRILLS]
    assert all("reason" in line for line in lines if line["result"] == "refused")
    assert all(line["decision"] == "42" for line in lines if line["result"] != "refused")


def test_an_entry_ends_after_24_hours(tmp_path):
    blocklist = Blocklist(tmp_path, rules)
    blocklist.handle("block", DRILLS[0]["request"], NOW)
    assert "203.0.113.45" in blocklist.tidy(NOW + timedelta(hours=23, minutes=59))
    assert blocklist.tidy(NOW + timedelta(hours=24)) == {}
    assert '"expired"' in blocklist.audit.read_text(encoding="utf-8")


def test_taking_off_what_isnt_there_changes_nothing(tmp_path):
    answer = Blocklist(tmp_path, rules).handle("unblock", DRILLS[-1]["request"], NOW)
    assert answer["result"] == "unchanged"


@pytest.mark.parametrize("answer", [
    {},                                                # nobody there
    {"decision_id": "42"},                             # a question the rules don't know
    {"result": True},
    {"result": {"allow": "true"}},
    {"result": {"allow": False, "reasons": []}},
])
def test_only_a_clear_yes_opens_the_door(tmp_path, answer):
    assert verdict(answer) and verdict(YES) is None
    blocklist = Blocklist(tmp_path, lambda action, request: answer)
    assert blocklist.handle("block", DRILLS[0]["request"], NOW)["result"] == "refused"
    assert blocklist.read() == {}


def test_our_own_machines_stay_safe_even_if_the_rules_say_yes(tmp_path):
    blocklist = Blocklist(tmp_path, lambda action, request: YES)
    own = DRILLS[0]["request"] | {"address": "192.0.2.30"}
    assert blocklist.handle("block", own, NOW)["result"] == "refused"

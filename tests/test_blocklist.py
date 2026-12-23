"""The ten drills from the plan, and a few things that only show over time."""
import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

from blocklist import Blocklist

DRILLS = json.loads(Path("docs/responders/lab-blocklist-drills.json").read_text(encoding="utf-8"))
NOW = datetime(2026, 11, 24, 3, 0, tzinfo=UTC)


def test_all_drills_end_as_planned(tmp_path):
    blocklist = Blocklist(tmp_path)
    for drill in DRILLS:
        answer = blocklist.handle(drill["do"], drill["request"], NOW)
        assert answer["result"] == drill["expect"], drill["drill"]
    assert blocklist.read() == {}


def test_the_audit_remembers_every_drill_even_the_refused_ones(tmp_path):
    blocklist = Blocklist(tmp_path)
    for drill in DRILLS:
        blocklist.handle(drill["do"], drill["request"], NOW)
    lines = [json.loads(line) for line in blocklist.audit.read_text(encoding="utf-8").splitlines()]
    assert [line["result"] for line in lines] == [drill["expect"] for drill in DRILLS]
    assert all("reason" in line for line in lines if line["result"] == "refused")


def test_an_entry_ends_after_24_hours(tmp_path):
    blocklist = Blocklist(tmp_path)
    blocklist.handle("block", DRILLS[0]["request"], NOW)
    assert "203.0.113.45" in blocklist.tidy(NOW + timedelta(hours=23, minutes=59))
    assert blocklist.tidy(NOW + timedelta(hours=24)) == {}
    assert '"expired"' in blocklist.audit.read_text(encoding="utf-8")


def test_taking_off_what_isnt_there_changes_nothing(tmp_path):
    answer = Blocklist(tmp_path).handle("unblock", DRILLS[0]["request"], NOW)
    assert answer["result"] == "unchanged"

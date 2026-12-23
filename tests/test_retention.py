"""The page, the settings and the evidence have to tell the same story."""

import json
import re
from datetime import date
from pathlib import Path

from evidence_index import add, problems, read
from redact import BOUNDARY

RULES = json.loads(Path("policies/retention.json").read_text(encoding="utf-8"))["keep"]
DAYS = {rule["what"]: rule["days"] for rule in RULES}


def test_every_rule_has_an_end_and_a_reason():
    assert all(rule["days"] > 0 and rule["why"] and rule["ends"] for rule in RULES)


def test_the_page_shows_the_same_as_the_policy():
    page = Path("docs/retention.md").read_text(encoding="utf-8")
    assert [rule["what"] for rule in RULES if f"| {rule['what']} | {rule['days']} days |" not in page] == []


def test_the_settings_do_what_the_policy_says():
    compose = Path("compose/compose.yaml").read_text(encoding="utf-8")
    hours = int(re.search(r'EXECUTIONS_DATA_MAX_AGE: "(\d+)"', compose)[1])
    assert hours == DAYS["runs of the workflows"] * 24
    assert BOUNDARY["keep_log_months"] * 30 == DAYS["the visitors' book of the AI"]
    memory = json.loads(Path("compose/wazuh/alerts-policy.json").read_text(encoding="utf-8"))["policy"]
    age = memory["states"][0]["transitions"][0]["conditions"]["min_index_age"]
    assert age == f"{DAYS['alerts for searching']}d"


def test_every_report_about_an_incident_is_in_the_index_and_unchanged():
    reports = {path.as_posix() for path in Path("reports").glob("*.md")
               if re.match(r"\d\d-|case-\d|evidence-", path.name)}
    assert reports <= set(read())
    assert problems(read()) == []


def test_a_changed_letter_is_noticed(tmp_path, monkeypatch):
    report = tmp_path / "report.md"
    report.write_text("Nobody got in.\n", encoding="utf-8")
    index = {str(report): add([str(report)], date(2026, 12, 23))[str(report)]}
    assert problems(index) == []
    report.write_text("Nobody got in!\n", encoding="utf-8")
    assert problems(index) == [f"{report}: changed since 2026-12-23"]

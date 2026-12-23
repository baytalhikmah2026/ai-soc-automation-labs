"""The two halves of the AI policy must agree with each other, and with the rest of the project."""

import json
from pathlib import Path

BOUNDARY = json.loads(Path("ai/boundary.json").read_text(encoding="utf-8"))
CONTRACT = json.loads(Path("schemas/alert.schema.json").read_text(encoding="utf-8"))
POLICY = Path("ai/boundary-policy.md").read_text(encoding="utf-8")


def test_somebody_decided_about_every_field():
    undecided = set(CONTRACT["properties"]) - set(BOUNDARY["sees"]) - set(BOUNDARY["never_sees"])
    assert not undecided, f"nobody has decided yet: {undecided}"


def test_no_field_is_on_both_lists():
    assert not set(BOUNDARY["sees"]) & set(BOUNDARY["never_sees"])


def test_the_original_line_stays_away():
    assert "raw" in BOUNDARY["never_sees"]


def test_page_and_file_have_the_same_version():
    assert f"**Version:** {BOUNDARY['version']}," in POLICY


def test_the_page_names_every_reviewer():
    assert all(name.capitalize() in POLICY for name in BOUNDARY["reviewers"] + BOUNDARY["runbook_approvers"])


def test_the_page_says_how_long_the_log_is_kept():
    assert f"We keep the log for {BOUNDARY['keep_log_months']} months." in POLICY

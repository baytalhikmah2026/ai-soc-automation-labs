"""Only a clear yes with a name gets a page into the case."""

import json
from pathlib import Path

import pytest

from redact import BOUNDARY, pick
from review import decide

ALERT = pick("member-login-failed")
RESULT = {"correlation_id": ALERT["correlation_id"], "runbook": "failed-login", "prompt": "triage-v3", "draft": {
    "summary": "[MEMBER_1] failed to log in from [ADDRESS_1] on [HOST_1].", "evidence": [{"field": "severity", "quote": "low"}],
    "missing": [], "next_steps": ["Check who owns [ADDRESS_1]"], "confidence": "medium"}}


def test_a_yes_makes_a_note_and_the_member_stays_covered():
    outcome = decide(ALERT, RESULT, {"decision": "accept", "reviewer": "tomas"})
    assert outcome["event"] == "approved" and "accepted by Tomas" in outcome["note"]
    assert "198.51.100.145 on portal-01" in outcome["note"] and "[MEMBER_1]" in outcome["note"]


@pytest.mark.parametrize(("form", "event"), [
    ({}, "expired"),
    ({"decision": "refuse", "reviewer": "maja", "reason": "wrong address"}, "rejected"),
    ({"decision": "accept", "reviewer": "priya"}, "rejected"),
    ({"decision": "accept"}, "rejected"),
    ({"decision": "Yes please", "reviewer": "tomas"}, "rejected"),
])
def test_everything_else_is_a_no(form, event):
    outcome = decide(ALERT, RESULT, form)
    assert (outcome["event"], outcome["note"]) == (event, None)


def test_a_member_number_in_the_reason_disappears():
    outcome = decide(ALERT, RESULT, {"decision": "refuse", "reviewer": "maja", "reason": "LPM-204518 called us"})
    assert "204518" not in outcome["reason"]


def test_a_very_long_reason_is_cut_and_the_yes_still_counts():
    outcome = decide(ALERT, RESULT, {"decision": "accept", "reviewer": "tomas", "reason": "x" * 1000})
    assert outcome["event"] == "approved" and len(outcome["reason"]) == 300


def test_n8n_and_the_policy_know_the_same_severities():
    code = Path("workflows/n8n/code/ai-ticket.js").read_text(encoding="utf-8")
    assert f"DRAFTS_FOR = {json.dumps(BOUNDARY['drafts_for'])};" in code


@pytest.mark.parametrize("name", ["lq-ai-draft", "lq-ai-review"])
def test_the_ai_flows_have_no_key_to_the_blocklist(name):
    flow = Path(f"workflows/n8n/{name}.json").read_text(encoding="utf-8").lower()
    assert "blocklist" not in flow and "cortex" not in flow

"""The two numbers that an auditor asks for first."""
from labreport import count, report


def line(result, approved_by="maja", address="203.0.113.45"):
    return {"time": "2026-11-24T03:00:00+00:00", "action": "block", "address": address, "case": 93,
            "approved_by": approved_by, "requested_by": "tomas", "result": result}


def test_one_approval_covers_both_directions():
    assert count([line("blocked"), line("unblocked")])["Human approvals"] == 1


def test_a_refused_request_isnt_an_action():
    assert count([line("refused", approved_by="")]) == {"Human approvals": 0, "Unapproved actions": 0}


def test_an_action_without_a_name_stands_out():
    assert count([line("blocked", approved_by="")])["Unapproved actions"] == 1


def test_a_stranger_gets_a_line_of_its_own():
    text = report({"`10.20.30.40`": {"score": "unknown", "confidence": "none", "cases": [93]}}, [], {})
    assert "**Nobody knows these yet:** `10.20.30.40` (none)" in text

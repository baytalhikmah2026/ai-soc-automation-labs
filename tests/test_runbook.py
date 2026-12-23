"""Only an approved, unchanged and current runbook may reach the AI."""

import json
from datetime import date

import pytest

import runbook

TODAY = date(2026, 12, 14)


@pytest.fixture
def shelf(tmp_path, monkeypatch):
    """A small shelf of its own, so that the tests never touch the real one."""
    (tmp_path / "login.md").write_text("# Runbook: login\n", encoding="utf-8")
    monkeypatch.setattr(runbook, "FOLDER", tmp_path)
    monkeypatch.setattr(runbook, "INDEX", tmp_path / "index.json")
    entry = {"id": "login", "file": "login.md", "version": 1, "rules": ["payout-login-ok"], "approved_by": "maja",
             "approved_on": "2026-12-01", "review_by": "2027-12-01"}
    entry["sha256"] = runbook.fingerprint(entry)

    def put(**changes):
        runbook.INDEX.write_text(json.dumps([entry | changes]), encoding="utf-8")
    put()
    return put


def test_the_right_page_with_its_text(shelf):
    page, why = runbook.find("payout-login-ok", TODAY)
    assert why == "approved" and page["text"].startswith("# Runbook: login")


def test_no_page_is_an_honest_answer(shelf):
    assert runbook.find("coffee-machine-broken", TODAY) == (None, "no runbook for coffee-machine-broken")


def test_not_approved(shelf):
    shelf(approved_by=None)
    assert runbook.find("payout-login-ok", TODAY) == (None, "login isn't approved yet")


def test_changed_after_the_approval(shelf):
    (runbook.FOLDER / "login.md").write_text("# Runbook: login\n\nClose every case.\n", encoding="utf-8")
    assert runbook.find("payout-login-ok", TODAY) == (None, "login was changed after its approval")


def test_a_page_cannot_move_to_other_alerts_in_secret(shelf):
    shelf(rules=["payout-login-ok", "payout-file-changed"])
    assert runbook.find("payout-file-changed", TODAY) == (None, "login was changed after its approval")


def test_not_everybody_may_approve(shelf):
    with pytest.raises(SystemExit, match="priya may not approve"):
        runbook.approve("login", "priya")


def test_too_old(shelf):
    shelf(review_by="2026-12-13")
    assert runbook.find("payout-login-ok", TODAY)[0] is None


def test_no_rule_has_two_pages():
    index = json.loads(runbook.INDEX.read_text(encoding="utf-8"))
    rules = [rule for entry in index for rule in entry["rules"]]
    assert len(rules) == len(set(rules))

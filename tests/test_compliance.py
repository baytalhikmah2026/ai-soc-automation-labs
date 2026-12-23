"""A folder for an auditor may have gaps. It mustn't have holes that nobody has noticed."""

from datetime import date
from pathlib import Path

import pytest

from compliance import PAGE, page, read, sign, state

PLAN = read()


def test_every_proof_is_really_there():
    missing = [f"{rule['rule']}: {file}" for rule in PLAN["rules"] for file in rule["proof"] if not Path(file).exists()]
    assert missing == []


def test_whoever_has_no_proof_says_so():
    assert [rule["rule"] for rule in PLAN["rules"] if not rule["proof"] and not rule.get("gap")] == []


def test_the_page_shows_the_same_as_the_list():
    assert PAGE.read_text(encoding="utf-8") == page(PLAN)


def test_the_page_never_says_that_were_compliant():
    assert "doesn't say that we're compliant" in page(PLAN)
    assert {state(rule) for rule in PLAN["rules"]} <= {"can be shown", "partly", "open"}


@pytest.mark.parametrize(("rule", "word"), [
    ({"proof": ["a.md"]}, "can be shown"),
    ({"proof": ["a.md"], "gap": "half of it"}, "partly"),
    ({"proof": [], "gap": "all of it"}, "open"),
])
def test_three_states(rule, word):
    assert state(rule) == word


def test_the_signature_covers_the_list_itself():
    assert "docs/compliance.json" in sign({"rules": []}, "elin", date(2026, 12, 23))["files"]

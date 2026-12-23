"""What the laboratory writes into a case: a finding with its limits, and never a verdict."""
from evidence import finding

ATTACKER = {
    "score": 90, "confidence": "high", "reasons": ["Guessed a password"],
    "sources": ["alert LQ-20261118-0165"], "limits": ["An address can get a new owner at any time"],
}
STRANGER = {"score": None, "confidence": "none", "reasons": ["Not in the book"], "sources": [],
            "limits": ["Unknown doesn't mean harmless"]}


def test_a_finding_names_its_source_and_its_limits():
    note = finding("203.0.113.45", ATTACKER)
    assert "score 90 of 100, confidence high" in note
    assert "Source: alert LQ-20261118-0165." in note
    assert "Keep in mind: An address can get a new owner at any time." in note


def test_no_score_is_said_in_words():
    note = finding("10.20.30.40", STRANGER)
    assert "no score" in note and "None" not in note


def test_the_laboratory_never_gives_a_verdict():
    for answer in (ATTACKER, STRANGER):
        note = finding("203.0.113.45", answer).lower()
        assert not any(word in note for word in ("block", "true positive", "false positive", "close the case"))

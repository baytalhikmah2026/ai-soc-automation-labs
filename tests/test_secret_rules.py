"""The smoke detector's own test: does our rule ring, and does no exception muffle it?"""

import re
import tomllib
from pathlib import Path

RULES = tomllib.loads(Path(".gitleaks.toml").read_text(encoding="utf-8"))
MADE_UP = "Lq1-" + "0" * 32    # put together here, so that this file doesn't ring the bell itself


def test_our_rule_knows_our_passwords():
    ours = next(rule for rule in RULES["rules"] if rule["id"] == "lindqvist-password")
    assert re.search(ours["regex"], f"MISP_PASSWORD={MADE_UP}")
    assert any(word in MADE_UP.lower() for word in ours["keywords"])


def test_no_exception_covers_a_password():
    for exception in RULES["allowlists"]:
        for pattern in exception["regexes"]:
            assert not re.search(pattern, MADE_UP)
            assert not re.search(pattern, f'curl -u "maja:{MADE_UP}"')


def test_every_exception_has_its_reason():
    assert all(exception.get("description") for exception in RULES["allowlists"])

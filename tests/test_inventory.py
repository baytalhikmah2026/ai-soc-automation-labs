"""Every secret has a line on the page, and no line has a secret in it."""

from datetime import date

import pytest

from inventory import PAGE, due, in_the_settings, on_the_page, renewed

TEXT = PAGE.read_text(encoding="utf-8")
SECRETS = on_the_page(TEXT)
SAMPLE = "| `SOME_KEY` | a door | you | 2026-01-01 | 6 months | with a script |\n"


def test_the_page_and_the_settings_know_the_same_secrets():
    assert SECRETS.keys() == in_the_settings()


def test_a_secret_without_an_end_needs_a_reason():
    for line in TEXT.splitlines():
        if "| never |" in line:
            assert "never:" in line, line


@pytest.mark.parametrize(("today", "late"), [(date(2026, 6, 29), 0), (date(2026, 6, 30), 1)])
def test_after_six_months_it_is_due(today, late):
    assert len(due(on_the_page(SAMPLE), today)) == late


def test_a_new_date_changes_nothing_else():
    after = renewed(SAMPLE, "SOME_KEY", date(2026, 7, 1))
    assert after == SAMPLE.replace("2026-01-01", "2026-07-01")

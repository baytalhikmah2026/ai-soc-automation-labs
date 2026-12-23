"""Does our own instrument think correctly? These tests need neither Cortex nor Docker."""
import pytest

from lq_lookup import find, read_book

BOOK = read_book()


def kinds(address):
    return [entry["kind"] for entry in find(address, BOOK)]


def test_the_attacker_is_in_the_book():
    assert kinds("203.0.113.45") == ["attacker"]


def test_our_own_server_is_recognised():
    assert kinds("192.0.2.10") == ["own"]


def test_a_neighbour_of_the_attacker_is_unknown():
    assert kinds("203.0.113.4") == []


def test_something_that_is_no_address_is_refused():
    with pytest.raises(ValueError):
        find("payout-01", BOOK)


def test_an_empty_book_is_no_answer(tmp_path):
    page = tmp_path / "addresses.json"
    page.write_text('{"as_of": "2026-11-20", "entries": []}')
    with pytest.raises(ValueError, match="empty"):
        read_book(page)

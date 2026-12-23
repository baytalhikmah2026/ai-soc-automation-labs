"""The audit has to notice a draft that slipped past the gate, and it must forget in time."""

from datetime import UTC, datetime

from ai_audit import summary, tidy, without_a_note, without_a_yes

BOOK = [
    {"event": "drafted", "case": 63, "time": "2026-12-23T10:00:00+00:00"},
    {"event": "approved", "case": 63, "reviewer": "tomas", "time": "2026-12-23T10:05:00+00:00"},
    {"event": "drafted", "case": 64, "time": "2026-12-23T10:06:00+00:00"},
    {"event": "refused", "case": 65, "time": "2026-12-23T10:07:00+00:00"},
]
NOTE = "AI draft, read and accepted by Tomas.\n\nSomebody logged in."


def test_the_numbers_add_up():
    numbers = summary(BOOK)
    assert (numbers["asked for a draft"], numbers["accepted by a person"], numbers["still in the tray"]) == (3, 1, 1)


def test_a_note_with_its_line_is_fine():
    assert without_a_yes({63: [NOTE, "Looked at the log, all quiet."]}, BOOK) == []


def test_a_note_without_a_line_stands_out():
    assert len(without_a_yes({64: [NOTE]}, BOOK)) == 1
    assert len(without_a_yes({63: [NOTE, NOTE]}, BOOK)) == 1
    assert len(without_a_yes({63: [NOTE.replace("Tomas", "Maja")]}, BOOK)) == 1


def test_a_yes_without_a_note_stands_out():
    assert without_a_note({63: [NOTE]}, BOOK) == []
    assert len(without_a_note({63: []}, BOOK)) == 1
    assert without_a_note({}, BOOK) == []    # the case is gone, there's nothing to compare


def test_old_lines_go():
    assert tidy(BOOK, datetime(2027, 12, 1, tzinfo=UTC)) == []
    assert tidy(BOOK, datetime(2027, 1, 10, tzinfo=UTC)) == BOOK

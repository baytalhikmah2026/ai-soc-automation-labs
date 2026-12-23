"""The numbers for the scoreboard, and the promise that no indicator is on the page."""

from ctireport import RELEASED, answers, approvals


def event(published=True, distribution="4", tag=RELEASED):
    return {"published": published, "distribution": distribution, "EventTag": [{"Tag": {"name": tag}}]}


def test_only_what_left_the_house_is_counted():
    assert approvals([event(), event(distribution="0"), event(published=False)]) == {"Human approvals": 1, "Unapproved actions": 0}


def test_a_note_without_a_release_stands_out():
    assert approvals([event(tag="tlp:amber")]) == {"Human approvals": 0, "Unapproved actions": 1}


def test_silence_isnt_the_same_as_nothing_found():
    board = answers([["Noticeboard: 1 known\n..."], ["Noticeboard: nothing found about 192.0.2.30."],
                     ["Noticeboard: no answer (403)."], ["Seen again"]])
    assert board == {"known": 1, "nothing found": 1, "no answer": 1, "nothing to ask": 1}

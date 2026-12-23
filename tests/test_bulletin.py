"""What goes out to partners can't be called back. So we look very closely."""

import pytest

from bulletin import bulletin, harmless


def line(value="lindqvist-payout.test", kind="domain", score=94, labels=("tlp:green", "PAP:GREEN"), story="PayoutPhish"):
    return {"value": value, "type": kind, "decay_score": [{"score": score}],
            "Tag": [{"name": name} for name in labels], "Event": {"info": story}}


def text(*lines):
    return bulletin("nordvik", list(lines), "2026-12-01")


def test_the_strictest_label_wins_and_stands_first_and_last():
    rows = text(line(), line("203.0.113.45", "ip-src", labels=("tlp:amber", "PAP:AMBER"), story="Other")).strip().splitlines()
    assert rows[0].startswith("**TLP:AMBER**")
    assert rows[-1] == rows[0]


def test_nobody_can_click_on_a_link():
    assert harmless("https://lindqvist-payout.test/confirm") == "hxxps://lindqvist-payout[.]test/confirm"
    assert "https://" not in text(line("https://lindqvist-payout.test/confirm", "url"))


def test_an_expired_line_stays_out():
    assert "old[.]test" not in text(line(), line("old.test", score=12))


@pytest.mark.parametrize("lines", [
    [],
    [line(score=12)],
    [line(), line(labels=("PAP:GREEN",), story="Other")],
    [line(labels=("tlp:red", "PAP:RED"))],
    [line(story="Mail to member LPM-204518")],
])
def test_better_no_bulletin_than_a_bad_one(lines):
    with pytest.raises(SystemExit):
        text(*lines)

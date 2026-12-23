# Lab 46 Stretch Challenge: solution

Goal: the older the book, the less sure the instrument is.

A new function at the end of `lq_judge.py`, and one more line at the top (`from datetime import date`):

```python
LEVELS = ["none", "low", "medium", "high"]


def fade(confidence, as_of, today):
    """One step less sure for every 90 days since the book was written. Never below low."""
    if confidence == "none":
        return "none"
    steps = (today - date.fromisoformat(as_of)).days // 90
    return LEVELS[max(1, LEVELS.index(confidence) - steps)]
```

Three tests in `tests/test_lq_judge.py` (and `fade` in the import, plus `from datetime import date`):

```python
def test_a_fresh_book_keeps_its_confidence():
    assert fade("high", "2026-11-20", date(2026, 12, 1)) == "high"


def test_after_half_a_year_we_are_less_sure():
    assert fade("high", "2026-11-20", date(2027, 5, 20)) == "low"


def test_a_known_face_never_becomes_a_stranger():
    assert fade("medium", "2026-11-20", date(2030, 1, 1)) == "low"
```

Why does `fade` get today's date from outside, and doesn't ask the clock itself? Because then a test can play any day in
the calendar. A test that looks at the real clock is green today and red in spring.

If you want to keep it, `judge` needs the date, too: `fade(confidence, book["as_of"], date.today())`. In the course, we
go on without it: `git restore cortex tests`.

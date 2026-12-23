"""Our formula must agree with MISP's, and our states with the policy."""

import pytest

from ageing import lifespan, score, state


# These three were read from MISP itself
@pytest.mark.parametrize(("days", "expected"), [(3, 77.66), (30, 40.15), (60, 17.43)])
def test_same_score_as_misp(days, expected):
    assert score(95, days) == pytest.approx(expected, abs=0.01)


def test_nothing_is_left_after_the_lifetime():
    assert score(95, 90) == 0


@pytest.mark.parametrize(("points", "expected"), [(95, "active"), (45, "active"), (44.9, "review"), (30, "review"), (29.9, "expired")])
def test_states(points, expected):
    assert state(points) == expected


@pytest.mark.parametrize(("base", "days"), [(95, 42), (55, 19), (0, 0)])
def test_days_in_the_policy(base, days):
    assert round(lifespan(base)) == days

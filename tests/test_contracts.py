"""Every contract gets good samples, and spoilt ones that have to be refused for the right reason."""

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator


def load(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


CONTRACTS = {path.name.split(".")[0]: load(path) for path in sorted(Path("schemas").glob("*.schema.json"))}
SAMPLES = {path.stem: load(path) for path in sorted(Path("tests/contracts").glob("*.json"))}


def good(name: str) -> list[dict]:
    return [load(sample) if isinstance(sample, str) else sample for sample in SAMPLES[name]["good"]]


def refused_at(name: str, sample: dict) -> set[str]:
    """All the places where this contract says no. An empty set means: it fits."""
    checker = Draft202012Validator(CONTRACTS[name], format_checker=Draft202012Validator.FORMAT_CHECKER)
    return {error.json_path for error in checker.iter_errors(sample)}


def spoil(sample: dict, change: dict) -> dict:
    """A copy with one thing changed. "asset.ip" means: go into asset, and change ip there."""
    copied = copy.deepcopy(sample)
    for place, value in change.items():
        *way, last = [int(step) if step.isdigit() else step for step in place.split(".")]
        box = copied
        for step in way:
            box = box[step]
        box[last] = value
    return copied


SPOILT = [pytest.param(name, bad, id=f"{name}: {bad['why']}") for name in SAMPLES for bad in SAMPLES[name]["bad"]]
NEEDED = [(name, field) for name in CONTRACTS for field in CONTRACTS[name]["required"]]


def test_no_contract_without_samples():
    assert set(SAMPLES) == set(CONTRACTS)
    assert all(SAMPLES[name]["good"] and len(SAMPLES[name]["bad"]) >= 2 for name in SAMPLES)


@pytest.mark.parametrize("name", SAMPLES)
def test_good_samples_fit(name):
    assert [refused_at(name, sample) for sample in good(name)] == [set()] * len(good(name))


@pytest.mark.parametrize(("name", "bad"), SPOILT)
def test_a_spoilt_sample_is_refused_for_the_right_reason(name, bad):
    assert refused_at(name, spoil(good(name)[0], bad["change"])) == {bad["breaks"]}


@pytest.mark.parametrize(("name", "field"), NEEDED)
def test_nothing_that_is_needed_may_be_missing(name, field):
    sample = {key: value for key, value in good(name)[0].items() if key != field}
    assert "$" in refused_at(name, sample)

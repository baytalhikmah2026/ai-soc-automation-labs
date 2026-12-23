"""Our playbooks have to pass both gates, and nobody gets to an action without a yes."""

import copy
import json
from pathlib import Path

import pytest

from playbook import first_gate, restricts, second_gate

PATHS = sorted(Path("playbooks").glob("*.json"))
ATTACK = json.loads(Path("playbooks/credential-attack.json").read_text(encoding="utf-8"))


@pytest.fixture
def ours():
    return copy.deepcopy(ATTACK)


def step(playbook: dict, name: str) -> dict:
    return next(step for step in playbook["workflow"].values() if step.get("name") == name)


def key_of(playbook: dict, name: str) -> str:
    return next(key for key, step in playbook["workflow"].items() if step.get("name") == name)


@pytest.mark.parametrize("path", PATHS, ids=lambda path: path.stem)
def test_both_gates_open(path):
    playbook = json.loads(path.read_text(encoding="utf-8"))
    assert first_gate(playbook) == []
    assert second_gate(playbook) == []


def test_there_is_something_to_guard():
    assert any(restricts(step) for step in ATTACK["workflow"].values())


def test_the_official_form_wants_an_agent_for_every_action(ours):
    del step(ours, "Call Tier 2")["agent"]
    assert first_gate(ours)


def test_only_our_gate_notices_a_misspelt_field(ours):
    step(ours, "Call Tier 2")["out_arg"] = ["__approved__"]
    assert first_gate(ours) == []
    assert "out_arg" in second_gate(ours)[0]


def test_a_shortcut_past_the_approval_is_found(ours):
    step(ours, "Call Tier 2")["on_completion"] = key_of(ours, "Block the address")
    assert first_gate(ours) == []
    assert "'Block the address' can be reached without a yes" in second_gate(ours)


def test_a_no_must_not_lead_to_the_action_either(ours):
    step(ours, "Has a named person said yes?")["on_false"] = key_of(ours, "Block the address")
    assert "'Block the address' can be reached without a yes" in second_gate(ours)


def test_a_door_into_nothing_is_found(ours):
    del ours["workflow"][key_of(ours, "Tell the owner")]
    assert "there's nothing there" in " ".join(second_gate(ours))


def test_a_step_that_nobody_reaches_is_found(ours):
    step(ours, "Is it one of our own services?")["on_true"] = key_of(ours, "Write the summary")
    assert "nobody ever gets to 'Tell the owner'" in second_gate(ours)

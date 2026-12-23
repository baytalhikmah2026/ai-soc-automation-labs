"""The recipes in Git: clean, complete, and only with neighbours that we know. Works without n8n."""

import copy
import json
import re
from pathlib import Path

import pytest

from workflows import in_git, report

ALL = in_git()
IDS = {workflow["id"] for workflow in ALL.values()}
CODE = {path.read_text(encoding="utf-8").strip() for path in Path("workflows/n8n/code").glob("*.js")}
KEYS = {"lqWebhookToken01", "lqTheHiveKey0001", "lqMispKey0000001", "lqMailpit0000001", "lqAiReview000001"}
NEIGHBOURS = {"checker", "thehive", "misp", "localhost", "kuma"}


@pytest.mark.parametrize("name", ALL)
def test_a_recipe_carries_nothing_it_should_not(name):
    workflow = ALL[name]
    assert workflow["pinData"] == {}    # pinned data can be real alerts
    assert [node["name"] for node in workflow["nodes"] if node.get("disabled")] == []
    used = {key["id"] for node in workflow["nodes"] for key in node.get("credentials", {}).values()}
    assert used <= KEYS


@pytest.mark.parametrize("name", ALL)
def test_only_neighbours_we_know(name):
    assert set(re.findall(r"https?://([\w.-]+)", json.dumps(ALL[name]["nodes"]))) <= NEIGHBOURS


@pytest.mark.parametrize("name", ALL)
def test_the_code_in_the_box_is_the_code_in_the_file(name):
    for node in ALL[name]["nodes"]:
        if "jsCode" in node["parameters"]:
            assert node["parameters"]["jsCode"].strip() in CODE, node["name"]


def test_every_call_reaches_a_workflow_that_exists():
    for workflow in ALL.values():
        for node in workflow["nodes"]:
            if node["type"].endswith(".executeWorkflow"):
                assert node["parameters"]["workflowId"]["value"] in IDS, node["name"]


def test_the_comparison_notices_each_kind_of_difference():
    book = {"lq-book": ALL["lq-book"]}
    changed = copy.deepcopy(book)
    changed["lq-book"]["nodes"][1]["disabled"] = True
    moved = copy.deepcopy(book)
    moved["lq-book"]["nodes"][1]["position"] = [0, 0]
    assert report(book, book, book) == [] == report(book, moved, book)
    assert len(report(book, changed, book)) == 2      # not in Git, and not published
    assert len(report(book, changed, changed)) == 1   # it's running, but Git doesn't know it
    assert "switched off" in report(book, book, {})[0]
    assert "not in Git" in report({}, book, {})[0] and "not in n8n" in report(book, {}, {})[0]

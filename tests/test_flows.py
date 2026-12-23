"""The map has to show the whole house, and no way out may be a surprise."""

from pathlib import Path

import yaml

from flows import PAGE, page, problems, read

PLAN = read()
HELPERS = {"toolbox", "wazuh-certs", "cortex-prepare", "ollama-load"}    # they work once and leave
# Waiting for a decision. This list is meant to become empty
OPEN = ["wazuh.manager to makers: nobody has decided this"]


def test_every_service_is_on_the_map():
    house = yaml.safe_load(Path("compose/compose.yaml").read_text(encoding="utf-8"))["services"]
    working = set(house) - HELPERS
    on_the_map = {flow[end] for flow in PLAN["flows"] for end in ("from", "to")}
    assert working - on_the_map == set()
    assert on_the_map - working == {"you", *PLAN["outside"]}


def test_no_way_out_is_a_surprise():
    assert problems(PLAN) == OPEN


def test_data_about_members_would_be_noticed():
    leak = {"from": "n8n", "to": "partners", "what": "a case", "personal": ["members"], "decided_by": "maja"}
    assert problems({**PLAN, "flows": [leak]}) == ["n8n to partners: data about members leaves the house"]


def test_the_page_shows_the_same_as_the_list():
    assert PAGE.read_text(encoding="utf-8") == page(PLAN)

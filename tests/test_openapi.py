"""The menu and the kitchen have to say the same: no dish without a line, no line without a dish."""

import json
import re
import threading
import urllib.error
import urllib.request
from http.server import HTTPServer
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator
from openapi_spec_validator import validate

import blocklist
import checker

MENU = Path("docs/openapi/soc-api.yaml")
DOORS = yaml.safe_load(MENU.read_text(encoding="utf-8"))
ALERT = Path("data/samples/payout-test.json").read_bytes()
BAD_ALERT = Path("data/samples/bad-time.json").read_bytes()
REQUEST = {"address": "203.0.113.45", "case": 93, "approved_by": "maja", "requested_by": "tomas"}
TOKEN = {"Authorization": "Bearer only-for-this-test"}


def test_the_menu_fits_the_standard():
    validate(DOORS, base_uri=MENU.resolve().as_uri())


def test_every_contract_the_menu_points_to_exists():
    """The official check doesn't follow these arrows, so we do."""
    others = {ref for ref in re.findall(r'\$ref: "([^"]+)"', MENU.read_text(encoding="utf-8")) if not ref.startswith("#")}
    assert others
    for ref in others:
        Draft202012Validator.check_schema(json.loads((MENU.parent / ref).read_text(encoding="utf-8")))


def on_the_menu(house: str) -> set[str]:
    return {path for path, door in DOORS["paths"].items()
            if any(house in place["url"] for place in door.get("servers", DOORS["servers"]))}


def answers_of(nodes: dict, arrows: dict, start: str) -> set[str]:
    """Follow the arrows from a door to every box that answers."""
    codes, waiting, seen = set(), [start], set()
    while waiting:
        name = waiting.pop()
        if name in seen:
            continue
        seen.add(name)
        if nodes[name]["type"].endswith("respondToWebhook"):
            codes.add(str(nodes[name]["parameters"]["options"].get("responseCode", 200)))
        waiting += [arrow["node"] for way in arrows.get(name, {}).get("main", []) for arrow in way or []]
    return codes


def test_n8n_has_the_doors_and_the_answers_on_the_menu():
    found = {}
    for path in Path("workflows/n8n").glob("*.json"):
        workflow = json.loads(path.read_text(encoding="utf-8"))
        nodes = {node["name"]: node for node in workflow["nodes"]}
        for node in workflow["nodes"]:
            if node["type"].endswith(".webhook"):
                assert node["parameters"]["authentication"] == "headerAuth"
                door = f"/{node['parameters']['path']}", node["parameters"].get("httpMethod", "GET").lower()
                found[door] = answers_of(nodes, workflow["connections"], node["name"]) | {"403"}    # n8n's own no
    written = {(path, method): set(DOORS["paths"][path][method]["responses"])
               for path in on_the_menu("5678") for method in ("get", "post") if method in DOORS["paths"][path]}
    assert found == written


@pytest.fixture
def kitchen(tmp_path, monkeypatch):
    """Opens the two real services on free doors of this computer, only for the test."""
    monkeypatch.setenv("BLOCKLIST_TOKEN", "only-for-this-test")
    servers = {"checker": HTTPServer(("127.0.0.1", 0), checker.Desk),
               "blocklist": HTTPServer(("127.0.0.1", 0), blocklist.Door)}
    servers["blocklist"].blocklist = blocklist.Blocklist(tmp_path, lambda action, request: {
        "result": {"allow": request.get("approved_by") == "maja", "reasons": []}})
    for server in servers.values():
        threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
    yield {house: f"http://127.0.0.1:{server.server_port}" for house, server in servers.items()}
    for server in servers.values():
        server.shutdown()
        server.server_close()


def knock(address: str, body: bytes | None = None, headers: dict | None = None) -> tuple[str, dict]:
    try:
        with urllib.request.urlopen(urllib.request.Request(address, data=body, headers=headers or {}), timeout=10) as answer:
            return str(answer.status), json.load(answer)
    except urllib.error.HTTPError as no:
        return str(no.code), json.load(no)


ORDERS = [
    ("checker", "/health", None, {}, "200"),
    ("checker", "/validate", ALERT, {}, "200"),
    ("checker", "/validate", BAD_ALERT, {}, "422"),
    ("checker", "/validate", b"not an alert", {}, "400"),
    ("checker", "/draft", b"{}", {}, "400"),
    ("checker", "/note", b"{}", {}, "400"),
    ("blocklist", "/health", None, {}, "200"),
    ("blocklist", "/block", json.dumps(REQUEST).encode(), TOKEN, "200"),
    ("blocklist", "/block", json.dumps(REQUEST | {"approved_by": "tomas"}).encode(), TOKEN, "403"),
    ("blocklist", "/block", b"{}", {}, "401"),
    ("blocklist", "/unblock", b"not a request", TOKEN, "400"),
]


@pytest.mark.parametrize("house, path, body, headers, code", ORDERS, ids=lambda value: value if isinstance(value, str) else "")
def test_the_kitchen_serves_what_the_menu_promises(kitchen, house, path, body, headers, code):
    status, answer = knock(kitchen[house] + path, body, headers)
    assert status == code
    promise = DOORS["paths"][path]["get" if body is None else "post"]["responses"][code]
    if "$ref" in promise:
        promise = DOORS["components"]["responses"][promise["$ref"].split("/")[-1]]
    Draft202012Validator(promise["content"]["application/json"]["schema"]).validate(answer)


def test_no_door_of_the_checker_is_missing_on_the_menu():
    assert on_the_menu("checker") == {"/health", *checker.ROUTES}


def test_every_door_on_the_menu_is_open(kitchen):
    for house in kitchen:
        for path in on_the_menu(house) - {"/health"}:
            assert knock(kitchen[house] + path, b"{}")[0] != "404", path
        assert knock(kitchen[house] + "/something-else", b"{}")[0] == "404"

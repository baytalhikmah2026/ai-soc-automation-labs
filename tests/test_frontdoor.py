"""The plan of the doors has to match the real house."""

import re
from pathlib import Path

import yaml

PAGE = Path("docs/front-door.md").read_text(encoding="utf-8")
CADDY = Path("compose/caddy/Caddyfile").read_text(encoding="utf-8")
HOUSE = yaml.safe_load(Path("compose/compose.yaml").read_text(encoding="utf-8"))["services"]
SETTINGS = dict(re.findall(r"(?m)^(\w+)=(.*)$", Path(".env.example").read_text(encoding="utf-8")))


def doors() -> list[tuple[str, str]]:
    """Every published port: (service, "who may knock:door on this computer:door inside")."""
    def fill(text: str) -> str:
        return re.sub(r"\$\{(\w+)[^}]*\}", lambda name: SETTINGS[name[1]], text)
    return [(name, fill(port)) for name, one in HOUSE.items() for port in one.get("ports", [])]


def test_nobody_outside_this_computer_may_knock():
    assert [door for door in doors() if not door[1].startswith("127.0.0.1:")] == []


def test_every_door_is_on_the_plan():
    missing = [name for name, port in doors()
               if not port.endswith(":443") and f"localhost:{port.split(':')[1]}" not in PAGE]
    assert missing == []


def test_every_name_of_the_porter_is_on_the_plan():
    names = re.findall(r"(?m)^(\S+\.localhost)\b", CADDY)
    assert names and all(f"`https://{name}`" in PAGE for name in names)


def test_the_porter_keeps_the_meter_readings_in_the_house():
    assert re.search(r"(?m)^\s*respond /metrics\* 404$", CADDY)


def test_only_the_hatch_has_openings_and_never_to_a_database():
    assert {name for name, _ in doors()} == {"hatch"}
    behind = {desk.split(":")[0] for desk in HOUSE["hatch"]["command"].split()[2:]}
    assert behind.isdisjoint({"cassandra", "elasticsearch", "misp-db", "misp-cache", "ollama", "blocklist", "opa"})

"""The lists of ingredients have to belong to the jars that we cook with today."""

import re
import tomllib
from pathlib import Path

import yaml

LISTS = Path("reports/parts")
SERVICES = yaml.safe_load(Path("compose/compose.yaml").read_text(encoding="utf-8"))["services"].values()
BUILT = [service["image"].split(":")[0] for service in SERVICES if "build" in service]
PINNED = re.compile(r'"([\w-]+)(?:\[[\w,-]+\])?==([\w.]+)"')


def ingredients(name: str) -> dict[str, str]:
    lines = (LISTS / f"{name}.txt").read_text(encoding="utf-8").splitlines()
    return {name: version for _, name, version in (line.split("  ") for line in lines)}


def test_every_image_we_build_has_a_list():
    assert BUILT
    assert [image for image in BUILT if not ingredients(image)] == []


def test_the_front_desk_has_the_package_that_we_ordered():
    ordered = PINNED.findall(Path("compose/checker/Dockerfile").read_text(encoding="utf-8"))
    assert ordered
    for name, version in ordered:
        assert ingredients("lindqvist-checker").get(name) == version, "build the image again, then run tools/parts.sh"


def test_the_list_of_the_project_is_up_to_date():
    lock = tomllib.loads(Path("uv.lock").read_text(encoding="utf-8"))
    found = ingredients("project")
    old = {part["name"]: part["version"] for part in lock["package"] if found.get(part["name"]) != part["version"]}
    assert old == {}, "run tools/parts.sh"

"""The matrix has to know exactly what's running, and whether it fits together."""

import re
from datetime import date
from pathlib import Path

import yaml

from matrix import PAGE, ends_soon, misfits, page, read

MATRIX = read()
SETTINGS = dict(re.findall(r"(?m)^(\w+)=(.*)$", Path(".env.example").read_text(encoding="utf-8")))


def running() -> dict[str, str]:
    """Every image of the house, with its version: {"caddy": "2.11.9-alpine"}"""
    house = yaml.safe_load(Path("compose/compose.yaml").read_text(encoding="utf-8"))["services"]
    names = {re.sub(r"\$\{(\w+)[^}]*\}", lambda name: SETTINGS[name[1]], one["image"]) for one in house.values()}
    return dict(name.rsplit(":", 1) for name in names)


def test_the_matrix_knows_every_image_and_its_version():
    assert {image: one["version"] for one in MATRIX["parts"] for image in one["images"]} == running()


def test_everything_that_runs_fits_together():
    now = running()
    assert misfits(MATRIX, {one["part"]: now[one["images"][0]] for one in MATRIX["parts"]}) == []


def test_every_part_has_a_licence():
    assert [one["part"] for one in MATRIX["parts"] if not one["licence"]] == []


def test_a_date_that_comes_closer_is_noticed():
    assert ends_soon(MATRIX, date(2026, 12, 23)) == ["Elasticsearch: 23 days left"]
    assert ends_soon(MATRIX, date(2026, 10, 1)) == []


def test_the_page_shows_the_same_as_the_list():
    assert PAGE.read_text(encoding="utf-8") == page(MATRIX)

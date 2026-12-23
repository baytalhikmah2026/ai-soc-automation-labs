"""The map in the README and the list of owners have to match the real house."""

import re
import subprocess
from pathlib import Path

from owners import fits, owners, rules

FILES = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"],
                       capture_output=True, text=True, check=True).stdout.splitlines()
FILES = [file for file in FILES if Path(file).exists()]
EXTRAS = {"stretch", "cheatsheets"}    # only in the downloaded copy of the course
PEOPLE = {"you", "maja", "tomas", "priya", "elin", "jonas"}
BOOK = rules(Path("OWNERS").read_text(encoding="utf-8"))


def test_the_map_shows_every_folder_and_no_other():
    on_the_map = set(re.findall(r"^\| `([^`/]+)/` \|", Path("README.md").read_text(encoding="utf-8"), flags=re.M))
    in_the_house = {file.split("/")[0] for file in FILES if "/" in file} - EXTRAS
    assert on_the_map == in_the_house


def test_every_line_of_the_list_still_has_a_place():
    empty = [place for place, _ in BOOK if not any(fits(place, file) for file in FILES)]
    assert empty == []


def test_only_people_we_know_are_owners():
    assert {name for _, people in BOOK for name in people} <= PEOPLE
    assert all(people for _, people in BOOK)


def test_the_lowest_line_that_fits_decides():
    assert owners("tools/redact.py", BOOK) == ["jonas", "you"]
    assert owners("tools/hive.sh", BOOK) == ["you"]
    assert owners("README.md", BOOK) == ["maja"]

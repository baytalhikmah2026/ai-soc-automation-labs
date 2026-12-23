"""A review counts only if a second person has answered all the questions."""

import re
from pathlib import Path

import pytest

RECORDS = sorted(Path("docs/reviews").glob("[0-9]*.md"))
QUESTIONS = re.findall(r"^\| (\d+) \|", Path("docs/detection-review.md").read_text(encoding="utf-8"), flags=re.M)


def name(record: str, role: str) -> str:
    return re.search(rf"^\| \*\*{role}\*\* \| (.+) \|$", record, flags=re.M)[1].strip().lower()


@pytest.mark.parametrize("path", RECORDS, ids=lambda path: path.stem)
def test_two_people_and_all_answers(path):
    record = path.read_text(encoding="utf-8")
    assert name(record, "Author") != name(record, "Reviewer")
    answers = re.findall(r"^(\d+)\. \*\*.+?\*\* (?=\S)", record, flags=re.M)
    assert answers == QUESTIONS

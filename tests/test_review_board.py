"""The board may ask, "How do you know?" So every claim on the page has to lead somewhere."""

import re
from datetime import date
from pathlib import Path

PAGE = Path("docs/review-board.md")
TEXT = PAGE.read_text(encoding="utf-8")
PEOPLE = {"Elin", "Maja", "Tomas", "Jonas", "Priya"}


def rows(heading: str) -> list[list[str]]:
    """The table below a heading, line by line, without its two header lines."""
    part = TEXT.split(f"\n## {heading}\n")[1].split("\n## ")[0]
    table = [line for line in part.splitlines() if line.startswith("|")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in table[2:]]


def test_every_claim_has_a_proof_that_exists():
    for question, *_, proof in rows("What could go wrong"):
        links = re.findall(r"\]\(([^)]+)\)", proof)
        assert links, f"no proof: {question}"
        missing = [link for link in links if not (PAGE.parent / link).exists()]
        assert missing == [], question


def test_all_six_questions_are_asked():
    assert len(rows("What could go wrong")) == 6


def test_every_weak_spot_has_a_person_and_a_day():
    for spot, _, who, day in rows("What we know isn't good"):
        assert who in PEOPLE, f"nobody looks after: {spot}"
        assert date.fromisoformat(day) > date(2026, 12, 23), f"no real day: {spot}"


def test_every_decision_is_on_the_list_of_decisions():
    records = {file.name for file in Path("docs/adr").glob("0*.md")} - {"0000-template.md"}
    listed = set(re.findall(r"\]\((0[^)]+\.md)\)", Path("docs/adr/README.md").read_text(encoding="utf-8")))
    assert records == listed

"""What we can say about the detections without waking Wazuh: numbers, techniques, and a sample for every rule."""

import shutil
import subprocess
from collections import Counter
from pathlib import Path

import pytest

import check_attack
from detect import expectation, read

OURS = [rule.get("id") for path in Path("detections/wazuh").glob("*.xml") for rule in check_attack.rules(path)]
FILES = [read(path.read_text(encoding="utf-8")) for path in sorted(Path("detections/tests").glob("*.txt"))]
CASES = [case for cases, _ in FILES for case in cases]
UNTESTED = {number: reason for _, untested in FILES for number, reason in untested.items()}


def test_every_number_is_ours_and_used_once():
    assert [number for number, times in Counter(OURS).items() if times > 1] == []
    assert all(100100 <= int(number) <= 100249 for number in OURS)


def test_every_rule_has_a_sample_that_rings_and_one_that_stays_silent():
    rings = {expected["rule"] for case in CASES for expected, _ in case.lines}
    silent = {number for case in CASES for number in case.silent}
    assert set(OURS) - UNTESTED.keys() - rings == set()
    assert set(OURS) - UNTESTED.keys() - silent == set()


def test_a_rule_without_samples_needs_a_reason():
    assert UNTESTED.keys() <= set(OURS)
    assert all(len(reason) > 20 for reason in UNTESTED.values())


def test_every_case_has_its_own_name():
    assert [name for name, times in Counter(case.name for case in CASES).items() if times > 1] == []


def test_an_expectation_is_read_correctly():
    assert expectation("100101:7 dstuser=svc-payout") == {"rule": "100101", "level": "7", "dstuser": "svc-payout"}


def test_the_techniques_exist():
    with pytest.raises(SystemExit) as end:
        check_attack.main()
    assert end.value.code == 0


@pytest.mark.skipif(not shutil.which("sigma"), reason="sigma isn't on this computer (Lab 19)")
def test_sigma_has_nothing_to_complain_about():
    checked = subprocess.run(["sigma", "check", "--fail-on-issues", "detections/sigma"], capture_output=True, text=True)
    assert checked.returncode == 0, checked.stdout + checked.stderr

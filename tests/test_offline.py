"""The suitcase: complete, unchanged, and without a key in it."""

import re
from pathlib import Path

import offline
from matrix import read as matrix

MANIFEST = offline.read()


def test_every_image_of_the_house_is_on_the_list():
    ours = {f"{image}:{one['version']}" for one in matrix()["parts"] for image in one["images"]}
    assert {one["image"] for one in MANIFEST["images"]} == ours


def test_every_image_has_a_fingerprint():
    assert all(re.fullmatch(r"sha256:[0-9a-f]{64}", one["digest"]) for one in MANIFEST["images"])


def test_the_archives_and_the_keys_stay_out_of_git():
    ignored = Path(".gitignore").read_text(encoding="utf-8").splitlines()
    assert {"offline/*.tar", "offline/*.bundle", ".env"} <= set(ignored)
    assert ".env" in MANIFEST["never"]


def test_a_changed_archive_is_noticed(tmp_path, monkeypatch):
    monkeypatch.setattr(offline, "FOLDER", tmp_path)
    (tmp_path / "a.tar").write_bytes(b"layers")
    packed = {"packed": {"a.tar": offline.fingerprint(tmp_path / "a.tar"), "b.tar": "0"}}
    assert offline.check(packed) == ["b.tar: not in the suitcase"]
    (tmp_path / "a.tar").write_bytes(b"layerz")
    assert offline.check(packed)[0] == "a.tar: not the archive that we packed"

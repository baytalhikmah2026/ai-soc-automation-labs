# The buttons of this project. `make` on its own shows them all.
.PHONY: help lint test detect owners check

## make help     this list
help:   ; @sed -n 's/^## //p' Makefile

## make lint     send every file through the hand-wash station
lint:   ; uv run pre-commit run --all-files

## make test     every test that needs no running service
test:   ; uv run pytest -q

## make detect   does every detection still ring? (Wazuh has to be awake)
detect: ; @uv run python tools/detect.py

## make owners   who has to look at what you've changed?
owners: ; @uv run python tools/owners.py

## make check    everything that has to be green before a merge
check:  lint test

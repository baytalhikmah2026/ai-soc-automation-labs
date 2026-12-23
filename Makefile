# The buttons of this project. `make` on its own shows them all.
.PHONY: help lint test policy detect workflows owners rights check inspect

## make help       this list
help:   ; @sed -n 's/^## //p' Makefile

## make lint       send every file through the hand-wash station
lint:   ; uv run pre-commit run --all-files

## make test       every test that needs no running service
test:   ; uv run pytest -q

## make policy     are the house rules tidy, readable and right, and is every desk in a closed room?
policy: ; @bash tools/policy.sh && bash tools/egress.sh

## make detect     does every detection still ring? (Wazuh has to be awake)
detect: ; @uv run python tools/detect.py

## make workflows  is n8n still cooking by the recipes in Git? (n8n has to be awake)
workflows: ; @uv run python tools/workflows.py

## make owners     who has to look at what you've changed?
owners: ; @uv run python tools/owners.py

## make rights     does everybody have the right key, and only that one? (asks every desk that's awake)
rights: ; @uv run python tools/rights.py

## make check      everything that has to be green before a merge
check:  lint test policy

## make inspect    the health inspector: check, detect and workflows, one after the other
inspect: check detect workflows

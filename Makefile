# The buttons of this project. `make` on its own shows them all.
.PHONY: help test owners check

## make help     this list
help:   ; @sed -n 's/^## //p' Makefile

## make test     every test that needs no running service
test:   ; uv run pytest -q

## make owners   who has to look at what you've changed?
owners: ; @uv run python tools/owners.py

## make check    everything that has to be green before a merge
check:  test

# ADR-0001: Run every service in containers

- **Status:** accepted
- **Date:** 2026-11-02
- **Decided by:** Maja Eriksson, Tomas Berg, SOC automation engineer

## Context

The platform needs five large services that want different versions of the same building
blocks. Four people share it, on Windows, macOS and Linux laptops. The last manual
installation of a case manager took three days and could not be removed cleanly.

## Decision

We run every service in Docker containers, started from one Compose plan in this repository.

## Options we looked at

- One virtual machine per person: familiar, but large, slow to copy, and an Intel machine
  does not run well on newer Macs.
- Everything installed directly on one server: fast, but the services disturb each other.
- Containers: small, the same on every laptop, and easy to remove.

## Consequences

- Good: a new colleague starts the platform with one command.
- Good: we can try a new version and go back within minutes.
- Bad: a laptop needs 16 GB of memory, and we start only the profiles we need.
- Bad: whoever may use Docker has nearly administrator rights on that computer.

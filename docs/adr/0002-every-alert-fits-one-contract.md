# ADR-0002: Every alert fits one contract

- **Status:** accepted
- **Date:** 2026-11-02
- **Decided by:** Maja Eriksson, Priya Nair, SOC automation engineer

## Context

Alerts will come from Wazuh, from e-mail and from partner funds, and each source uses its own
names for the same things. If every workflow has to understand every source, each new source
breaks something that worked before.

## Decision

We describe the shape of an alert once, in `schemas/`, and check every alert against it before
any automation acts on it. An alert that does not fit is put aside for a person to look at.

## Options we looked at

- Each workflow reads each source directly: quick at first, more fragile with every source.
- One shared contract, checked at the entrance: more work now, one place to change later.

## Consequences

- Good: workflows only have to know one shape.
- Good: a broken alert is stopped at the door and does not end up as a broken case.
- Bad: every new source needs a translation step.
- Bad: a change to the contract touches everything behind it, so contracts carry a version.

# ADR-0005: Elasticsearch 8 stays until Cortex moves

- **Status:** accepted
- **Date:** 2026-12-23
- **Decided by:** Elin Strand, Maja Eriksson, Jonas Lund

## Context

TheHive and Cortex share one Elasticsearch, version 8.19. Its maker repairs version 8 until 2027-01-15.
TheHive could take version 9 already. Cortex can't. So nobody in the house can move alone.

## Decision

We stay on the last 8.19 for now, because only two services reach it, in a room without a way out. On 2027-01-11
we look whether Cortex has learned version 9. If it hasn't by 2027-03-31, we separate the two: TheHive gets
version 9, and Cortex keeps a small version 8 of its own.

## Options we looked at

- Move everything to version 9 now: Cortex would stand still, and with it every lookup.
- Separate them today: possible, but one more database, about 1 GB more memory, and a move of all cases in a hurry.
- Do nothing and say nothing: the cheapest one, until somebody asks.

## Consequences

- Good: no move in a hurry. There's a date, and a second way that's already thought through.
- Bad: for some weeks we run a database that nobody repairs. The closed room makes that smaller, not zero.
- Bad: Tomas has to look at Elastic's security notes every Monday until this is done.

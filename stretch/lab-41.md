# Lab 41 Stretch Challenge: solution

Goal: see what Cortex can see, and write the decision down.

```bash
docker compose exec cortex curl -s --unix-socket /var/run/docker.sock http://docker/containers/json \
  | jq -r '.[].Names[0]' | sort
```

```text
/lq-cortex
/lq-elasticsearch
```

You'll probably see more names: every running container of this computer is in the list, also those of your other
projects. And Cortex can't only look. On the same line, it could stop them, or start new ones.

The page for `docs/adr/0004-cortex-may-start-containers.md`:

```markdown
# ADR-0004: Cortex may start containers

- **Status:** accepted
- **Date:** 2026-11-23
- **Decided by:** Maja Eriksson, Tomas Berg, SOC automation engineer

## Context

Every examination in Cortex runs in a fresh container. For that, Cortex needs access to Docker.
Whoever has this access is nearly the administrator of the computer.

## Decision

Cortex gets the Docker socket, with limits around it.

## Options we looked at

- Run the instruments as plain programs inside Cortex: no socket, but all of them share one room,
  and each needs its own version of everything.
- Give Cortex a Docker of its own inside its container: needs a privileged container, which is no better.
- The socket behind a filter that only lets a few commands through: good, but one more service to look after.

## Consequences

- Good: every examination starts clean and leaves nothing behind.
- Good: the rooms have no way out, so a sample stays in the building.
- Bad: if somebody takes over Cortex, the whole computer is at risk. So: it isn't root, its door is on
  127.0.0.1 only, and only instruments from our own folder are allowed.
- In production: a machine of its own for Cortex, or the filter.
```

Don't forget the new line in `docs/adr/README.md`.

# Lab 4 Stretch Challenge: solution

Goal: a second service, `notepad`, in its own profile `practice`, reachable by name.

1. Add this block under `toolbox` in `compose/compose.yaml` (same indentation as `toolbox`):

```yaml
  notepad:
    image: ubuntu:24.04
    container_name: lq-notepad
    command: ["sleep", "infinity"]
    init: true
    profiles: ["practice"]
    networks: [soc]
```

2. Start both groups and let the toolbox look up the new name:

```bash
docker compose -f compose/compose.yaml --profile core --profile practice up -d
docker exec lq-toolbox getent hosts notepad
```

```text
172.24.0.3      notepad
```

3. Tidy up. The course doesn't need this service, so take it out again:

```bash
docker compose -f compose/compose.yaml --profile core --profile practice down
git restore compose/compose.yaml
```

Why it works: both services are on the network `soc`, and Docker answers for every service name on
that network. The profile only decides who is awake, not who may talk to whom.

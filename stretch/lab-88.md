# Lab 88, Stretch: Docker's own diaries get an end

**Once for all.** At the top of `compose/compose.yaml`, below `name: lindqvist`:

```yaml
x-diary: &diary
  logging:
    driver: json-file
    options: { max-size: "10m", max-file: "3" }
```

Everything that begins with `x-` is ignored by Compose. It's only a shelf for things that you want to use again. Then, in
each service, one line directly below its name:

```yaml
  caddy:
    <<: *diary
    image: caddy:2.11.9-alpine
```

Starting is what makes it count, because the limit belongs to the container:

```bash
docker compose --profile soar up -d --wait
docker inspect lq-caddy --format '{{json .HostConfig.LogConfig}}'
```

```text
{"Type":"json-file","Config":{"max-file":"3","max-size":"10m"}}
```

**The row in the policy.** There's no number of days here, because the log ends by size. The honest way is a period that
it certainly doesn't exceed in a busy house, and the truth in `ends`:

```json
    {
      "what": "Docker's own logs", "where": "each container, docker compose logs", "days": 30,
      "why": "to see why a service fell over",
      "ends": "by itself: at 3 files of 10 MB for each container, usually earlier"
    },
```

The same row goes into `docs/retention.md`, otherwise a test gets in touch.

OPA's decisions are in such a log, too. They're the reason why somebody was allowed to do something. The number of the
decision and the answer are in `cortex/blocklist/audit.jsonl`, and that one stays for five years.

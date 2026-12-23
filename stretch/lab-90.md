# Lab 90, Stretch: a restore plan for MISP

`docs/restore-misp.md`, one possible answer:

```markdown
# If MISP's disk dies

**What belongs together** (all from the same moment, with MISP asleep):

| Shelf | Why |
|---|---|
| `lq-misp-db-data` | events, people, groups: nearly everything |
| `lq-misp-config-data` | the settings, and MISP's own keys |
| `lq-misp-files-data` | attachments and lists |

**What we don't copy:** `lq-misp-cache-data` (waiting jobs, builds itself up again) and `lq-misp-logs-data`.

**What has to come from the safe:** from `.env` the database password, MISP's encryption key and the salt. Without the
salt, no password fits any more. Without the encryption key, the keys to other MISPs can't be read.

**What the practice house mustn't have:** a way out. A second MISP with the same identity could share events with our
partners. So `internal: true`, no port, and no worker that sends anything.

**The question at the end:** not "does the page open?", but "how many events are there, and does event 1 still carry its
TLP label?"

**How much may be lost:** one day. The feeds come back by themselves. What our own people wrote doesn't.
```

How do you find out what belongs together? `docker compose config` shows which service mounts which volume:

```bash
docker compose --profile cti config --format json |
  jq -r '.services | to_entries[] | select(.key | startswith("misp")) | .key as $s | .value.volumes[]?
         | select(.type == "volume") | "\($s)\t\(.source)\t\(.target)"'
```

What was taken over from Lab 89: everything asleep, one moment, new volumes, no door, one good question, a clock. What
had to change: TheHive has three kinds of storage and MISP has a database that knows nearly everything. And the danger is
a different one. A copied TheHive would only confuse *us*. A copied MISP talks to *others*.

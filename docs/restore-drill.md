# The restore drill

How to do it: `bash tools/backup.sh n8n`, then `bash tools/restore-drill.sh backups/n8n-…`. The same with `thehive`.
Everything is unpacked into new volumes, in a house without doors (`compose/restore.yaml`). At the end:
`bash tools/restore-drill.sh clean`.

## What we measured

| Service | Date | In the copy | Running again after | What was missing |
|---|---|---|---|---|
| n8n | 2026-12-23 | 8 workflows, 4 secrets, all readable | 4 min 17 s | nothing |
| TheHive | 2026-12-23 | 11 cases | 5 min | the one case that was opened after the copy |

## What we promise

| Service | We may lose at most | It runs again within | So we make a copy |
|---|---|---|---|
| n8n | 1 day | 1 hour | every night, and before each update |
| TheHive and Cortex | 1 day | 2 hours | every night, and before each update |

The promise is much longer than the measured time. In a real accident, somebody first has to notice it, find a new
computer, and fetch the key from the safe.

## What belongs together

- **n8n:** one volume, and `N8N_ENCRYPTION_KEY` from `.env`. Without the key, the copy is worthless.
- **TheHive:** three volumes from the same moment, and the passwords from `.env`. Cortex is asleep meanwhile, because it
  uses the same card index. Its reports are only there, so they are in the same copy.
- **`.env` is never in the copy.** Elin keeps it somewhere else.

## What we haven't tried yet

- MISP and Wazuh. Their volumes aren't copied by the tool.
- A restore on a different computer.
- The makers of Elasticsearch don't support copies of the data folder, only their own snapshots. For us it worked in
  this drill. That's a good reason to repeat it, and none to rely on it blindly.

Next drill: 2027-03-23, or after the next big update.

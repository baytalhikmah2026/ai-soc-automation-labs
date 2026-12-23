# How long do we trust an indicator?

An address that attacked us in November may belong to a bakery in March. So every indicator gets a score
that falls from day to day. The numbers for the tools are in `cti/ageing.json`.

## Where it starts: how sure are we?

| Confidence | Points | When |
|---|---|---|
| high | 95 | we, or a partner we know, have seen it with our own eyes |
| moderate | 55 | it fits, but we've only seen it once, or somebody told somebody |
| low | 0 | a rumour. It's never used for detection |
| no label | 50 | nobody has thought about it yet |

## What the score means

| Score | State | What happens |
|---|---|---|
| 45 or more | active | may be used for detection |
| 30 to 44 | review | still used, and Tomas looks at it once a week |
| below 30 | expired | is no longer used. It stays on the board as knowledge |

| Confidence | Goes to review after | Expires after |
|---|---|---|
| high | about 25 days | about 42 days |
| moderate | about 3 days | about 19 days |

## Rules

1. The clock starts at `last_seen`, the day somebody really saw it. We always fill in this date.
2. Seen again? Then report a sighting, and the clock starts anew. Only a real observation counts, never "just in case".
3. Whoever edits a line after a sighting sets `last_seen` as well. Otherwise MISP goes back to the old date.
4. Confidence is not severity. "We're sure" and "it's bad" are two different things.
5. Expired doesn't mean harmless. It means: we don't know any more.
6. Owner of this page: Maja. She looks at the numbers twice a year.

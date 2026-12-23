# What the AI may do in this SOC

- **Version:** 1.0, 2026-12-07
- **Owner:** Elin Strand. **Members' data:** Jonas Lund. **Next look:** 2027-06-07, or earlier if something changes
- **For programs:** `ai/boundary.json`. If the two disagree, switch the AI off until they agree again.

## What it's for

An AI model writes a **draft** for the first look at an alert. It runs on our own computer, and nothing it
reads leaves the house. A person reads the draft, and that person decides.

## It may

1. sum up one alert, and point to the place in the alert where each statement comes from
2. say what's missing, and say "I don't know"
3. suggest the next checks from a runbook that Maja Eriksson has approved

## It may never

1. block, lock, delete, close or change anything
2. send something to somebody, inside or outside the house
3. decide: no verdict, no severity, no DORA class
4. judge people, whether members or colleagues

## What it sees

Only the fields under `sees` in `ai/boundary.json`, and even those only after redaction (Lab 63). It never sees
a member's number, a pension account, an original log line, a password or a key, and nothing with a red label.

## Who decides

Tomas Berg or Maja Eriksson reads each draft and accepts or refuses it, by name. With a no,
please write a reason, so that we can learn from it. Without a yes, no draft gets into a case. A yes to a draft is
**not** a yes to an action: ADR-0003 still applies.

## What we write down

Each use of the AI gets a line in a log: when, for which case, with which model and prompt, and who decided. Never
the content itself. We keep the log for 6 months.

## If something goes wrong

- Off switch: `docker compose stop ollama`. Cases are opened and worked on as before, only without drafts.
- A draft with a member's data in it: switch off first, then call Jonas Lund.
- Everybody who reads drafts knows this page, and knows that a well-written sentence can be wrong.

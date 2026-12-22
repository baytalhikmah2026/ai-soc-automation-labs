# ADR-0003: A human approves every response

- **Status:** accepted
- **Date:** 2026-11-02
- **Decided by:** Elin Strand, Maja Eriksson, Jonas Lund

## Context

Automation can block an address or lock an account within a second. It can also do that to a
member who only mistyped a password on payout day. The fund has to be able to explain every
action to its members and to an auditor.

## Decision

We let automation collect, check, enrich and prepare. Every action that changes something
outside the SOC waits for the approval of a named person, and that approval is recorded.

## Options we looked at

- Automatic response to everything: fastest, and mistakes happen at the same speed.
- No automation: safe from that risk, but the night shift cannot keep up.
- Automation prepares, a person approves: a few minutes slower, and explainable.

## Consequences

- Good: every action has a name and a reason behind it.
- Good: the AI assistant in Module 7 can draft, but it cannot act.
- Bad: at night a response waits until the person on duty has looked at it.

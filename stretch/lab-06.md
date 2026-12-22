# Lab 6 Stretch Challenge: solution

Goal: write ADR-0004 about a decision you made in Lab 5.

`docs/adr/0004-secrets-stay-out-of-git.md`:

```markdown
# ADR-0004: Secrets stay out of Git

- **Status:** accepted
- **Date:** 2026-11-03
- **Decided by:** Maja Eriksson, SOC automation engineer

## Context

The services need passwords and keys. The repository is shared, and everything that was ever
committed stays in its history.

## Decision

We list the names of all secrets in `.env.example` and keep the values in a private `.env` that
Git ignores. A script creates the values.

## Options we looked at

- Passwords in the Compose file: simple, and readable by everyone who gets the project.
- A vault service: best for a large team, too heavy for four people today.
- A private `.env` next to a public list: small, and easy to explain.

## Consequences

- Good: the project can be shared without a secret in it.
- Good: every colleague has their own passwords.
- Bad: a lost `.env` cannot be restored from Git, so running services need new passwords.
```

And its line in `docs/adr/README.md`:

```markdown
| [0004](0004-secrets-stay-out-of-git.md) | Secrets stay out of Git | accepted |
```

Your wording will be different, and that is fine. Check three things: the decision starts with
"We", at least one other option is named, and at least one consequence is a bad one.

# What we tell our partners, and what we keep to ourselves

A partner needs to know what the attacker does. Nobody needs to know from us what happened at our house.
Labels (`docs/cti-labels.md`) say **who** may read a note. The five gates (`docs/cti-promotion.md`) say **which finding**
may go. This page is about **the words around it**.

## Leave it out

| This gives us away | Why | What we do |
|---|---|---|
| a case number | whoever collects them can count our bad nights | `tidy` takes it out |
| the exact minute | it says when we noticed, and when somebody was at the desk | `tidy` keeps the day |
| "on our server", "a member" | it's a confession: we've been hit, and by whom | say what the attacker does, not where |
| accounts, machines, colleagues | a map for the next attacker | leave it out |
| who told us | that's their secret, not ours | leave it out, or ask them first |
| a member's number, in any form | it's a person. A hash of it, too: a million guesses take a second | never |

## The way of a note

1. Tomas looks at it: `uv run python tools/shareable.py look EVENT`
2. He tidies it up: `tidy`, then `title` and `say` for the words that only a person can find.
3. Maja releases it: `bash tools/misp-release.sh EVENT`. The gate looks once more, and refuses if something is left.
4. One of us reads it with the partner's key: `look EVENT --as nordvik`. What they see is what we've said.

## Before a new partner joins the group

- They have signed the sharing rules, and Elin knows about it. She tells the authority that we're in such a circle
  (DORA, Article 45).
- They'll see everything that has been released to the group so far, not just what comes next. So look through the old notes first.
- If they leave, we take them out of the group on the same day. What they've already read, they know.

## What this doesn't do

- `look` knows words, not meanings. "The server with the pensions" gets through. That's why a person reads it first, and a second one releases it.
- What a partner has fetched can't be called back.

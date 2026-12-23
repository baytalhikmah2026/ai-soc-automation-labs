# Stretch solution, Lab 64: take one rule away

Save your lab first. Then:

```bash
bash tools/ai.sh triage.py planned-change
sed -i.bak '/^3\. Never give/d' ai/prompts/triage.md
bash tools/ai.sh triage.py planned-change
bash tools/ai.sh triage.py payout-login-ok
rm ai/prompts/triage.md.bak
git restore ai/prompts/triage.md
```

The part "What happened", once with rule 3 and once without it:

| Alert | With "never give a verdict" | Without |
|---|---|---|
| `planned-change` | "The alert is labeled as a planned change." | "This is a planned change, but it's being monitored." |
| `payout-login-ok` | "The login used a service account that is normally used by a program." | "This action matches a known technique for initial access." |

Your sentences will be different ones. Look at the small words! With the rule, the AI *reports* what the alert says ("is
labeled as"). Without it, it's a bit more certain ("this *is* a planned change"). But it didn't write "harmless" or
"attack" either time, not even without the rule.

**So is rule 3 useless?** You can't tell from two alerts, and that's the real result. Two examples aren't proof, neither for
the rule nor against it. For that you need more tasks, always the same ones, and you'll build them in Lab 70.

**And one more thing:** a rule in a prompt is a *request*. Mostly the AI follows it. If something must never happen, you
need a check in your program as well. That one comes in the very next lab.

# Stretch solution, Lab 80: the tasting table for playbooks

Yours will look different, and that's fine. This one is `docs/playbook-review.md`:

```markdown
# The tasting table: how we review a playbook

For every change in `playbooks/`. Whoever wrote it doesn't review it.

| | Question | How do I find out? |
|---|---|---|
| 1 | What is supposed to be different afterwards, in one sentence? | the author says it, without looking at the file |
| 2 | **Who does something different at three in the morning from now on?** | print it for reading, and go through it with a finger |
| 3 | Does every way past an action lead through a named yes? | `uv run python tools/playbook.py` |
| 4 | Where do I go if the answer is no? | take the "no" at every fork, up to the end |
| 5 | Can the person do the step? | has Tier 1 the rights and the phone number? |
| 6 | Do the to-do list in the case and the runbook still fit? | `thehive/templates/`, `docs/runbooks/` |
| 7 | Has somebody played it through aloud? | names and date |

If question 7 has no names, the review isn't finished.
```

What was taken over from the detection review: one sentence first, a second person, one question that you may not skip,
and a button for whatever a computer can check. What had to change: a rule goes silent, but a playbook leaves a *person*
standing there. That's why the most important question asks about people, and why playing it through takes the place of
the replayed night.

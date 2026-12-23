# The tasting table: how we review a detection

For every change in `detections/`. Whoever wrote it doesn't review it. The answers go into `docs/reviews/`.

| | Question | Where do I look? |
|---|---|---|
| 1 | What is supposed to be different afterwards, in one sentence? | the author says it, without looking at the rule |
| 2 | Who builds on this rule? | `uv run python tools/rule_family.py NUMBER` |
| 3 | **What will we no longer see?** | go through every new exception, and say aloud who could stand behind it |
| 4 | Is there a story for exactly that? | `detections/tests/`, a fire and a piece of toast |
| 5 | Is the exception as narrow as possible? | one address before a network, one account before `^svc-` |
| 6 | Has the Sigma original been changed, too? | `detections/sigma/MAPPING.md` says which one it is |
| 7 | Is the level still right? | the level says how bad it is, not how sure we are |
| 8 | Is there a runbook for it, and does it know this number? | `docs/runbooks/index.json` |
| 9 | Are both buttons green? | `make check` and `make detect` |

If question 3 has no answer, the review isn't finished.
"Nothing" is an answer only if you have looked.

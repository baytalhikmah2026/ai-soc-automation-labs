# Lab 47 Stretch Challenge: solution

Goal: if the laboratory doesn't answer, the case says so.

In `tools/evidence.py`, the first lines of `main` change places: first the task, then the instrument. And instead of
stopping, the program leaves a note:

```python
def main(number: str) -> None:
    task = next((t for t in case(number, {"_name": "tasks"}) if t["title"] in EVIDENCE_TASKS), None)
    if not task:
        raise SystemExit(f"Case #{number} has no task for evidence.")
    worker = next((a["id"] for a in tell("GET", "connector/cortex/analyzer?range=all") if a["name"] == INSTRUMENT), None)
    if not worker:
        tell("POST", f"task/{task['_id']}/log",
             {"message": f"No finding: {INSTRUMENT} didn't answer. Nobody has examined the addresses in this case yet."})
        raise SystemExit(f"{INSTRUMENT} isn't there. I've left a note in the case.")
```

To try it, you don't need to close the laboratory. Ask for an instrument that doesn't exist:

```bash
sed -i.bak 's/LqReputation_1_1/LqReputation_9_9/' tools/evidence.py
uv run tools/evidence.py "$CASE"
mv tools/evidence.py.bak tools/evidence.py
```

```text
LqReputation_9_9 isn't there. I've left a note in the case.
```

Now the next reader knows the difference between "examined, nothing found" and "nobody has looked".

In the course, we go on with the version from the lab: `git restore tools/evidence.py`.

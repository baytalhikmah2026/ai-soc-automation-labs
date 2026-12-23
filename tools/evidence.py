"""Ask the laboratory about the addresses in a case, and write each finding into the case as a note.

Usage: uv run tools/evidence.py CASE        e.g. uv run tools/evidence.py 93

It writes down findings. It never decides: no status, no tag, no closing.
"""

import json
import sys
import time
import urllib.request

from casereport import PAP_RED, TLP_STRICT, ask, case
from postroom import setting

INSTRUMENT = "LqReputation_1_1"
EVIDENCE_TASKS = ("Where does it come from?", "Check the evidence")


def tell(method: str, path: str, body: dict | None = None):
    """One request to TheHive, with n8n's key."""
    request = urllib.request.Request(
        f"http://localhost:{setting('THEHIVE_PORT')}/api/v1/{path}", method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {setting('THEHIVE_API_KEY')}"},
    )
    with urllib.request.urlopen(request, timeout=60) as answer:
        return json.load(answer)


def examine(worker: str, fact: dict) -> dict:
    """Send one fact to the laboratory, and wait up to three minutes for the report."""
    job = tell("POST", "connector/cortex/job", {"analyzerId": worker, "cortexId": "cortex", "artifactId": fact["_id"]})
    for _ in range(90):
        job = tell("GET", f"connector/cortex/job/{job['_id']}")
        if job["status"] in ("Success", "Failure"):
            break
        time.sleep(2)
    if job["status"] != "Success":
        raise SystemExit(f"{fact['data']}: no answer ({job['status']}). Look at the job in TheHive.")
    return job["report"]["full"]


def finding(address: str, answer: dict) -> str:
    """The report in a few sentences. Facts first, limits last, and no verdict."""
    score = "no score" if answer["score"] is None else f"score {answer['score']} of 100"
    name, _, version = INSTRUMENT.partition("_")
    return " ".join([
        f"Finding by {name} {version.replace('_', '.')} about `{address}`: {score}, confidence {answer['confidence']}.",
        f"Reason: {'; '.join(answer['reasons'])}.",
        f"Source: {'; '.join(answer['sources']) or 'none'}.",
        f"Keep in mind: {'; '.join(answer['limits'])}.",
    ])


def main(number: str) -> None:
    worker = next((a["id"] for a in tell("GET", "connector/cortex/analyzer?range=all") if a["name"] == INSTRUMENT), None)
    if not worker:
        raise SystemExit(f"{INSTRUMENT} isn't there. Is the laboratory open?")
    task = next((t for t in case(number, {"_name": "tasks"}) if t["title"] in EVIDENCE_TASKS), None)
    if not task:
        raise SystemExit(f"Case #{number} has no task for evidence.")
    known = {log["message"] for log in ask({"_name": "getTask", "idOrName": task["_id"]}, {"_name": "logs"})}

    for fact in case(number, {"_name": "observables"}):
        if fact["dataType"] != "ip":
            continue
        if fact["tlp"] >= TLP_STRICT or fact["pap"] >= PAP_RED:
            print("one address has a red label and stays at home")
            continue
        note = finding(fact["data"], examine(worker, fact))
        if note in known:
            print(f"{fact['data']}: already in the case")
            continue
        tell("POST", f"task/{task['_id']}/log", {"message": note})
        print(f"{fact['data']}: written into \"{task['title']}\"")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])

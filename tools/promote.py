"""Takes the discoveries of a case to the gate, and proposes what may leave the house.

    uv run python tools/promote.py 53 --sure high --why "Fake portal, found in a member's mail"
    uv run python tools/promote.py 53 --sure high --why "..." --send

Without --send, it only writes the candidate to cti/candidates/. The rules are in docs/cti-promotion.md.
"""

import argparse
import json
from datetime import UTC, datetime
from ipaddress import ip_address, ip_network
from pathlib import Path
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator, FormatChecker

LABELS = json.loads(Path("cti/labels.json").read_text(encoding="utf-8"))
OWN = json.loads(Path("cti/own-house.json").read_text(encoding="utf-8"))
SCHEMA = json.loads(Path("schemas/cti-candidate.schema.json").read_text(encoding="utf-8"))
AMBER = 2
SURE = 'estimative-language:confidence-in-analytic-judgment="{}"'


def misp_type(fact: dict) -> str | None:
    """TheHive's word for it, translated into MISP's. None means: this kind never leaves the house."""
    if fact["dataType"] == "hash":
        return "sha256" if len(fact["data"]) == 64 else None
    return {"ip": "ip-src", "domain": "domain", "url": "url", "mail": "email-src"}.get(fact["dataType"])


def ours(value: str) -> bool:
    # An address, a name, a link or a sender: what counts is the machine it leads to
    host = (urlsplit(value).hostname or "") if "://" in value else value.split("@")[-1].lower()
    try:
        return any(ip_address(host) in ip_network(net) for net in OWN["networks"])
    except ValueError:    # not an address, so it's a name
        return any(host == domain or host.endswith("." + domain) for domain in OWN["domains"])


def gate(fact: dict) -> str | None:
    """Gates 1 to 4. The answer is the reason why something stays here, or None: it may go on."""
    if misp_type(fact) is None:
        return "this kind never leaves the house"
    if fact["tlp"] > AMBER or fact["pap"] > AMBER or "member-data" in fact.get("tags", []):
        return "its label is stricter than amber"
    if ours(fact["data"]):
        return "it belongs to us"
    if not fact.get("ioc"):
        return "nobody has marked it as an IOC"
    return None


def day(fact: dict) -> str:
    """When did this fact come into the case?"""
    return datetime.fromtimestamp(fact["startDate"] / 1000, UTC).isoformat()


def candidate(number: int, facts: list[dict], known: set[str], sure: str, why: str) -> dict:
    passed = [fact for fact in facts if gate(fact) is None]
    strictest = {kind: max([fact[kind] for fact in passed], default=AMBER) for kind in ("tlp", "pap")}
    label = {kind: next(name for name, row in LABELS[kind].items() if row["thehive"] == strictest[kind]) for kind in strictest}
    return {
        "case": number,
        "proposed_by": "tomas",
        "reason": why,
        "confidence": sure,
        **label,
        "indicators": [
            {"type": misp_type(fact), "value": fact["data"], "last_seen": day(fact)} for fact in passed if fact["data"] not in known
        ],
        "seen_again": [fact["data"] for fact in passed if fact["data"] in known],
        "held_back": [{"kind": fact["dataType"], "why": gate(fact)} for fact in facts if gate(fact)],
        "decision": "proposed",
    }


def complaints(plan: dict) -> list[str]:
    checker = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
    places = {error.path[0] if error.path else "candidate" for error in checker.iter_errors(plan)}
    hints = {"reason": "reason: too short, or a member's number is in it",
             "indicators": "indicators: a value has the wrong form, or a member's number is in it"}
    return [hints.get(place, f"{place}: doesn't fit the contract") for place in sorted(places)]


def send(plan: dict) -> None:
    from mispapi import misp

    if not plan["indicators"] and not plan["seen_again"]:
        print("nothing to send")
    if plan["indicators"]:
        event = misp("tomas", "POST", "events/add", {
            "info": f"Candidate from case {plan['case']}: {plan['reason']}",
            "distribution": "0", "threat_level_id": "4", "analysis": "1",
        })["Event"]
        for name in (plan["tlp"], plan["pap"], 'workflow:state="draft"'):
            misp("tomas", "POST", "tags/attachTagToObject", {"uuid": event["uuid"], "tag": name})
        for line in plan["indicators"]:
            new = misp("tomas", "POST", f"attributes/add/{event['id']}",
                       {**line, "category": "Payload delivery" if line["type"] in ("email-src", "sha256") else "Network activity",
                        "to_ids": True, "distribution": "5"})["Attribute"]
            misp("tomas", "POST", "tags/attachTagToObject", {"uuid": new["uuid"], "tag": SURE.format(plan["confidence"])})
        print(f"pinned as event {event['id']}, only for us, not released")
    for value in plan["seen_again"]:
        misp("tomas", "POST", "sightings/add", {"values": [value], "source": f"Case {plan['case']}", "type": "0"})
        print(f"seen again: {value}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("case", type=int)
    parser.add_argument("--sure", required=True, choices=["high", "moderate", "low"])
    parser.add_argument("--why", required=True)
    parser.add_argument("--send", action="store_true")
    asked = parser.parse_args()

    from casereport import case
    from mispapi import misp

    facts = case(asked.case, {"_name": "observables"})
    values = [fact["data"] for fact in facts if gate(fact) is None]
    question = {"returnFormat": "json", "value": values, "to_ids": 1}
    known = {hit["value"] for hit in misp("tomas", "POST", "attributes/restSearch", question)["response"]["Attribute"]} if values else set()

    plan = candidate(asked.case, facts, known, asked.sure, asked.why)
    if found := complaints(plan):
        raise SystemExit("Refused. Nothing was written, nothing was sent.\n" + "\n".join(f"  ! {line}" for line in found))

    for line in plan["indicators"]:
        print(f"  goes to the board   {line['type']:<9} {line['value']}")
    for value in plan["seen_again"]:
        print(f"  already known       {value}")
    for line in plan["held_back"]:
        print(f"  stays here          {line['kind']:<9} {line['why']}")

    target = Path(f"cti/candidates/case-{asked.case}.json")
    if target.exists() and json.loads(target.read_text(encoding="utf-8"))["indicators"] and not plan["indicators"]:
        print("nothing new since last time")
        return
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")
    print(f"written: {target}")
    if asked.send:
        send(plan)


if __name__ == "__main__":
    main()

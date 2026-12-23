"""The judgement: how bad is it, how sure are we, and what don't we know?"""
import ipaddress

from lq_lookup import find

NOTES = {
    "attacker": "An address can get a new owner at any time",
    "own": "One of our own machines can be taken over, too",
    "members": "Many people can share one of these addresses",
}


def neighbours(address, book):
    """Attackers from the same block of 256 addresses."""
    ip = ipaddress.ip_address(address)
    near = []
    for entry in book["entries"]:
        network = ipaddress.ip_network(entry["network"])
        block = network.supernet(new_prefix=min(24, network.prefixlen))
        if entry["kind"] == "attacker" and ip in block:
            near.append(entry)
    return near


def judge(address, book):
    hits = find(address, book)
    near = [] if hits else neighbours(address, book)
    if hits:
        worst = max(hits, key=lambda entry: entry["score"])
        score, confidence = worst["score"], worst["confidence"]
        reasons = [entry["story"] for entry in hits]
        limits = [NOTES[entry["kind"]] for entry in hits]
    elif near:
        score, confidence = 40, "low"
        reasons = [f"Same block as {entry['network']}: {entry['story']}" for entry in near]
        limits = ["A neighbour isn't an accomplice"]
    else:
        score, confidence = None, "none"
        reasons = ["Not in the book"]
        limits = ["Unknown doesn't mean harmless"]
    return {
        "score": score,
        "confidence": confidence,
        "reasons": reasons,
        "sources": [entry["source"] for entry in hits + near],
        "limits": limits + [f"The book is from {book['as_of']}"],
    }

"""How fresh is what we know?

    uv run python tools/ageing.py EVENT             (its number or its uuid)

The score comes from MISP. The state and the days that are left come from our policy.
"""

import json
import sys
from pathlib import Path

POLICY = json.loads(Path("cti/ageing.json").read_text(encoding="utf-8"))


def score(base: float, days: float, policy: dict = POLICY) -> float:
    """The same formula as in MISP: slow or fast, it always starts at base and ends at zero."""
    if days >= policy["lifetime"]:
        return 0.0
    return base * (1 - (days / policy["lifetime"]) ** (1 / policy["decay_speed"]))


def state(points: float, policy: dict = POLICY) -> str:
    if points < policy["threshold"]:
        return "expired"
    return "review" if points < policy["review_below"] else "active"


def lifespan(base: float, policy: dict = POLICY) -> float:
    """After how many days does an indicator with this base score expire?"""
    if base < policy["threshold"]:
        return 0.0
    return policy["lifetime"] * (1 - policy["threshold"] / base) ** policy["decay_speed"]


def scored(who: str, question: dict) -> list[dict]:
    """Ask MISP for attributes, together with their score in our model."""
    from mispapi import misp

    models = misp(who, "GET", "decayingModel/index")
    model = next(m["DecayingModel"]["id"] for m in models if m["DecayingModel"]["name"] == POLICY["name"])
    question = {"returnFormat": "json", "includeDecayScore": 1, "decayingModel": model, **question}
    return misp(who, "POST", "attributes/restSearch", question)["response"]["Attribute"]


def main():
    print(f"{'what':<40} {'base':>4} {'score':>5}  {'state':<8} {'days left':>9}")
    for line in scored("maja", {"eventid": sys.argv[1], "to_ids": 1}):
        points = line["decay_score"][0]
        base, now = points["base_score"], points["score"]
        age = POLICY["lifetime"] * (1 - now / base) ** POLICY["decay_speed"] if base else 0
        left = max(0, lifespan(base) - age)
        value = line["value"] if len(line["value"]) <= 40 else line["value"][:37] + "..."
        print(f"{value:<40} {base:>4.0f} {now:>5.0f}  {state(now):<8} {left:>9.0f}")


if __name__ == "__main__":
    main()

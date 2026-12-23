# Stretch solution, Lab 73: who tests the tests?

Save this as `tmp/thin.py` (it's an experiment, so it doesn't go into Git), and start it with
`uv run python tmp/thin.py`:

```python
"""Takes one rule after the other out of each contract. Does any sample notice?"""

import copy
import sys

sys.path.insert(0, "tests")
import test_contracts as t

RULES = {"additionalProperties", "const", "enum", "format", "maximum", "maxItems", "maxLength",
         "minimum", "minItems", "minLength", "not", "pattern", "required"}


def places(node, way=()):
    """Every rule in the contract, with the way to it. Below "properties", the names are fields and not rules."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key in RULES and (not way or way[-1] != "properties"):
                yield (*way, key)
            yield from places(value, (*way, key))
    elif isinstance(node, list):
        for number, value in enumerate(node):
            yield from places(value, (*way, number))


def without(contract, way):
    thinner = copy.deepcopy(contract)
    box = thinner
    for step in way[:-1]:
        box = box[step]
    del box[way[-1]]
    return thinner


def somebody_notices(name):
    bad = all(t.refused_at(name, t.spoil(t.good(name)[0], b["change"])) == {b["breaks"]} for b in t.SAMPLES[name]["bad"])
    needed = all("$" in t.refused_at(name, {k: v for k, v in t.good(name)[0].items() if k != field})
                 for field in whole["required"])
    return not (bad and needed)


for name, whole in list(t.CONTRACTS.items()):
    ways = list(places(whole))
    missed = []
    for way in ways:
        t.CONTRACTS[name] = without(whole, way)
        if not somebody_notices(name):
            missed.append(".".join(map(str, way)))
    t.CONTRACTS[name] = whole
    print(f"{name:<14} {len(ways) - len(missed)} of {len(ways)} rules are watched")
    for way in missed[:3]:
        print(f"                 nobody notices: {way}")
```

```text
ai-triage      5 of 22 rules are watched
                 nobody notices: properties.summary.minLength
                 nobody notices: properties.summary.maxLength
                 nobody notices: properties.evidence.maxItems
ai-use         5 of 14 rules are watched
...
alert          9 of 41 rules are watched
...
```

Don't be shocked by the numbers! Nobody needs 41 spoilt samples. Read the list and ask one question for each line:
"What would happen if this rule were gone tomorrow, and nobody noticed?" With `summary.minLength`: hardly anything. With
`cti-candidate` and `additionalProperties`: a field with a name in it could travel to our partners. That one deserves a
sample:

```json
    { "why": "a note with a name comes along", "change": { "note": "ask Kerstin" }, "breaks": "$" }
```

Professionals call this **mutation testing**: you break the thing on purpose, a hundred times, and see how often the
tests wake up.

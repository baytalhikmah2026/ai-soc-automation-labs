"""Two gates for our playbooks: the official CACAO form, and what the form can't see.

    uv run python tools/playbook.py                                    check every playbook
    uv run python tools/playbook.py playbooks/credential-attack.json   print one for reading
"""

import json
import sys
from pathlib import Path
from posixpath import dirname, normpath

from jsonschema import Draft7Validator
from referencing import Registry, Resource

FORMS = Path("playbooks/cacao-schemas/schemas")
READ = {path.relative_to(FORMS).as_posix(): json.loads(path.read_text(encoding="utf-8")) for path in FORMS.rglob("*.json")}
# Every form is found in our own folder. What isn't there is an error, and nothing is fetched from the internet
SHELF = Registry().with_resources((form["$id"], Resource.from_contents(form)) for form in READ.values())
BY_TYPE = {form["title"]: name for name, form in READ.items()}


def first_gate(playbook: dict) -> list[str]:
    """Does it fit the official form?"""
    errors = Draft7Validator(READ["playbook.json"], registry=SHELF).iter_errors(playbook)
    return [f"{error.json_path}: {error.message[:150]}" for error in errors]


def fields(form: dict, folder: str) -> set[str]:
    """The fields that a form knows, together with those it inherits from others."""
    known = set(form.get("properties", {}))
    for part in form.get("allOf", []):
        known |= fields(part, folder)
    if "$ref" in form:
        name = normpath(f"{folder}/{form['$ref']}")
        known |= fields(READ[name], dirname(name))
    return known


def misspelt(value, way: str = "$") -> list[str]:
    """Fields that no form knows. The official check lets them pass."""
    found = []
    if isinstance(value, dict):
        if value.get("type") in BY_TYPE:
            name = BY_TYPE[value["type"]]
            found += [f"{way}: the field {key} doesn't exist" for key in value.keys() - fields(READ[name], dirname(name))]
        for key, inner in value.items():
            found += misspelt(inner, f"{way}.{key}")
    elif isinstance(value, list):
        for number, inner in enumerate(value):
            found += misspelt(inner, f"{way}[{number}]")
    return found


def doors(step: dict) -> list[tuple[str, str]]:
    return [(word, step[word]) for word in ("on_completion", "on_success", "on_failure", "on_true", "on_false") if word in step]


def restricts(step: dict) -> bool:
    return any(command.get("playbook_activity") == "restrict-access" for command in step.get("commands", []))


def walk(playbook: dict) -> list[str]:
    """Goes every way from start to end, and remembers whether somebody has said yes on this way."""
    steps, found, seen = playbook["workflow"], [], set()
    waiting = [(playbook["workflow_start"], False)]
    while waiting:
        here, approved = waiting.pop()
        if (here, approved) in seen:
            continue
        seen.add((here, approved))
        step = steps.get(here)
        if step is None:
            found.append(f"a door leads to {here}, and there's nothing there")
            continue
        if restricts(step) and not approved:
            found.append(f"'{step['name']}' can be reached without a yes")
        if step["type"] != "end" and not doors(step):
            found.append(f"'{step.get('name', here)}' is a dead end")
        for word, target in doors(step):
            yes = step.get("condition") == "__approved__:value = 'true'" and word == "on_true"
            waiting.append((target, approved or yes))
    reached = {here for here, _ in seen}
    found += [f"nobody ever gets to '{step.get('name', name)}'" for name, step in steps.items() if name not in reached]
    return found


def second_gate(playbook: dict) -> list[str]:
    people = playbook.get("agent_definitions", {})
    strangers = [f"'{step['name']}' is done by somebody who isn't on the list" for step in playbook["workflow"].values()
                 if "agent" in step and step["agent"] not in people]
    done = {command.get("playbook_activity") for step in playbook["workflow"].values() for command in step.get("commands", [])}
    missing = [f"the activity {name} is announced, but no step does it" for name in playbook["playbook_activities"]
               if name not in done]
    return misspelt(playbook) + strangers + missing + walk(playbook)


def in_words(playbook: dict) -> list[str]:
    steps = playbook["workflow"]
    number = {name: position for position, name in enumerate(steps)}
    lines = [f"{playbook['name']}: {playbook['description']}", ""]
    for name, step in steps.items():
        who = playbook["agent_definitions"][step["agent"]]["name"] if "agent" in step else ""
        lines.append(f"{number[name]:>2}  {step.get('name', step['type'])}" + (f"  [{who}]" if who else ""))
        lines += [f"      {command['command']}" for command in step.get("commands", [])]
        ways = {"on_true": "yes", "on_false": "no"}
        lines.append("      " + ", ".join(f"{ways.get(word, 'then')}: {number[target]}" for word, target in doors(step)))
    return [line.rstrip() for line in lines]


def main() -> None:
    if sys.argv[1:]:
        print("\n".join(in_words(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))))
        return
    wrong = 0
    for path in sorted(Path("playbooks").glob("*.json")):
        playbook = json.loads(path.read_text(encoding="utf-8"))
        found = first_gate(playbook) or second_gate(playbook)
        wrong += bool(found)
        print(f"{'WRONG' if found else 'ok':<6} {path.name}", *found, sep="\n       ")
    raise SystemExit(1 if wrong else 0)


if __name__ == "__main__":
    main()

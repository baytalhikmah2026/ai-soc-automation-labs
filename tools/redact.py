"""The black marker: what the AI may see of an alert, and nothing else.

    uv run python tools/redact.py payout-file-changed       the first alert of this kind from the alert day
    uv run python tools/redact.py my-alert.json             an alert from a file
    uv run python tools/redact.py --text "any sentence"

The rules: ai/boundary.json (which fields), ai/names.json (people and machines), cti/own-house.json (networks).
"""

import argparse
import json
import re
from collections import Counter
from ipaddress import ip_address, ip_network
from pathlib import Path

BOUNDARY = json.loads(Path("ai/boundary.json").read_text(encoding="utf-8"))
NAMES = json.loads(Path("ai/names.json").read_text(encoding="utf-8"))
OWN = json.loads(Path("cti/own-house.json").read_text(encoding="utf-8"))
ALERT_DAY = Path("data/alert-day/alert-day-v1.jsonl")


def any_of(words) -> str:
    return r"(?<![\w.-])(?i:" + "|".join(map(re.escape, words)) + r")(?![\w-])"


# The order matters: a link before the mail address in it, a mail address before the name in it
PATTERNS = {
    "SECRET": r"(?i:\bbearer\s+\S+|\b(?:password|passwd|token|secret|api[_-]?key)\s*[=:]\s*\S+)|\b(?=[A-Za-z+/_]*\d)[A-Za-z0-9+/_]{32,}",
    "LINK": r"\bhttps?://\S+",
    "EMAIL": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
    "IBAN": r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]){11,30}\b",
    "MEMBER": r"(?i:LPM-\d{6})",
    "PENSION": r"(?i:LQ-ACC-\d{4})",
    "SERVICE": r"(?i:\bsvc-[a-z]+)",
    "STAFF": any_of(NAMES["people"]),
    "HOST": any_of(NAMES["machines"]),
    "ADDRESS": r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?!\d|\.\d)|(?<![\w.:])[0-9A-Fa-f]{0,4}(?:[.:]+[0-9A-Fa-f]{1,4}){2,7}(?![\w:])",
}
COMES_BACK = {"ADDRESS", "HOST", "SERVICE", "STAFF"}    # a link stays covered: a member's number could be in it


def is_address(text: str) -> bool:
    try:
        return bool(ip_address(text))
    except ValueError:    # a time such as 02:17:31 looks similar
        return False


class Marker:
    """Covers values. The same value always gets the same placeholder."""

    def __init__(self) -> None:
        self.table: dict[str, str] = {}
        self.count: Counter = Counter()

    def cover(self, kind: str, value: str) -> str:
        if value not in self.table:
            self.count[kind] += 1
            self.table[value] = f"[{kind}_{self.count[kind]}]"
        return self.table[value]

    def text(self, text: str) -> str:
        for kind, pattern in PATTERNS.items():
            def replace(hit: re.Match) -> str:
                if kind == "ADDRESS" and not is_address(hit[0]):
                    return hit[0]
                return self.cover(kind, hit[0])
            text = re.sub(pattern, replace, text)
        return text

    def everything(self, thing):
        """The same for lists and for boxes inside boxes."""
        if isinstance(thing, dict):
            return {key: self.everything(value) for key, value in thing.items()}
        if isinstance(thing, list):
            return [self.everything(value) for value in thing]
        return self.text(thing) if isinstance(thing, str) else thing


def about(value: str) -> str:
    """What a placeholder hides, and what still matters: whose is it?"""
    if is_address(value):
        inside = any(ip_address(value) in ip_network(net) for net in OWN["networks"])
        return "one of our own addresses" if inside else "an address outside our house"
    if re.fullmatch(PATTERNS["MEMBER"], value):
        return "a member"
    if re.fullmatch(PATTERNS["SERVICE"], value):
        return "a service account, used by a program"
    if value.lower() in NAMES["people"]:
        return "a colleague"
    return NAMES["machines"].get(value.lower(), "unknown")


def redact(alert: dict) -> tuple[dict, Marker]:
    """An alert goes in. Out comes the copy for the AI, and the marker that knows what it covered."""
    marker = Marker()
    copy = {}
    # Of our machine, only the name. A second address would only invite the AI to mix up the two
    alert = alert | {"asset": {"name": alert["asset"]["name"]}}
    for field in BOUNDARY["sees"]:
        if field not in alert:
            continue
        copy[field] = marker.everything(alert[field])
    copy["asset"]["about"] = about(alert["asset"]["name"])
    for fact, seen in zip(alert["observables"], copy["observables"], strict=True):
        if fact["type"] == "user" and not re.fullmatch(r"\[[A-Z]+_\d+\]", seen["value"]):
            seen["value"] = marker.cover("ACCOUNT", fact["value"])    # not fully known: a real name could be in it
        if fact["type"] in ("ip", "user"):
            seen["about"] = about(fact["value"])
    return copy, marker


def leaks(text: str) -> list[str]:
    """The last look: which kinds of values are still readable?"""
    marker = Marker()
    marker.text(text)
    return sorted(marker.count)


def restore(alert: dict, text: str) -> str:
    """For our own people: addresses, machines and accounts come back. Members and links stay covered."""
    _, marker = redact(alert)
    for value, placeholder in marker.table.items():
        if placeholder.strip("[]").rsplit("_", 1)[0] in COMES_BACK:
            text = text.replace(placeholder, value)
    return text


def pick(name: str) -> dict:
    """An alert from a file, or the first one of this kind from the alert day."""
    if Path(name).exists():
        return json.loads(Path(name).read_text(encoding="utf-8"))
    for line in ALERT_DAY.read_text(encoding="utf-8").splitlines():
        if f'"id": "{name}"' in line or f'"id":"{name}"' in line:
            return json.loads(line)
    raise SystemExit(f"{name} is neither a file nor a rule of the alert day.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("alert", nargs="?")
    parser.add_argument("--text")
    args = parser.parse_args()
    if args.text:
        print(Marker().text(args.text))
        return
    if not args.alert:
        parser.error("which alert? Give a file, a rule, or --text")
    copy, marker = redact(pick(args.alert))
    print(json.dumps(copy, indent=2, ensure_ascii=False))
    print("covered: " + (", ".join(f"{kind} {n}" for kind, n in marker.count.items()) or "nothing"))
    print("still readable: " + (", ".join(leaks(json.dumps(copy))) or "nothing"))


if __name__ == "__main__":
    main()

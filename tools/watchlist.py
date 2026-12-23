"""Makes Wazuh's watchlists from what Maja has released on the noticeboard.

    uv run python tools/watchlist.py            write the lists
    uv run python tools/watchlist.py --empty    write empty lists, for the very first start

Afterwards: docker compose --profile wazuh up -d --wait --force-recreate wazuh.manager
"""

import sys
from pathlib import Path

from ageing import POLICY, scored
from promote import ours

FOLDER = Path("cti/watchlists")
LISTS = {"ip-src": "misp-ip", "domain": "misp-domain", "url": "misp-url"}
RELEASED = 'workflow:state="release"'


def refusal(hit: dict) -> str | None:
    """MISP has filtered already. We look again, because an alarm for the wrong thing costs somebody's night."""
    if RELEASED not in [tag["name"] for tag in hit.get("Tag", [])]:
        return "not released"
    if not hit["to_ids"]:
        return "not meant for detection"
    if hit["decay_score"][0]["score"] < POLICY["threshold"]:
        return "expired"
    if ours(hit["value"]):
        return "it belongs to us"
    if any(sign in hit["value"] for sign in '"\n\r'):
        return "a sign in it that would break the list"
    return None


def line(hit: dict) -> str:
    """KEY:NOTE. A key with a colon of its own needs quotes, otherwise Wazuh cuts it off at the first one."""
    key = f'"{hit["value"]}"' if ":" in hit["value"] else hit["value"]
    return f"{key}:event-{hit['event_id']}"


def lists(hits: list[dict]) -> dict[str, list[str]]:
    good = {}
    for hit in hits:
        if hit["type"] in LISTS and refusal(hit) is None:
            good.setdefault(LISTS[hit["type"]], {})[hit["value"]] = line(hit)    # each key only once
    return {name: sorted(good.get(name, {}).values()) for name in LISTS.values()}


def main():
    hits = [] if "--empty" in sys.argv else scored(
        "n8n", {"tags": [RELEASED], "to_ids": 1, "published": 1, "includeEventTags": 1, "type": list(LISTS)}
    )
    for hit in hits:
        if why := refusal(hit):
            print(f"left out: {hit['value']} ({why})")
    FOLDER.mkdir(parents=True, exist_ok=True)
    for name, rows in lists(hits).items():
        (FOLDER / name).write_text("".join(row + "\n" for row in rows), encoding="utf-8", newline="\n")
        print(f"{name:<12} {len(rows)}")


if __name__ == "__main__":
    main()

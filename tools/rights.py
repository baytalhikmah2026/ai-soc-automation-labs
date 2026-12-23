"""Does everybody have the keys that our list says, and only those?

    uv run python tools/rights.py                 ask every desk that's awake
    uv run python tools/rights.py TheHive n8n     only these two
    uv run python tools/rights.py --table         the matrix as a table, for docs/rbac-matrix.md
"""

import base64
import json
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from logtest import TLS
from postroom import setting

LIST = json.loads(Path("policies/people.json").read_text(encoding="utf-8"))
HERE = "://localhost:"


# Part 1: ask a desk who has a key. Every answer looks the same: {login: right}
def ask(url: str, headers: dict, body: dict | None = None) -> list | dict:
    letter = {"data": json.dumps(body).encode()} if body else {}
    note = {"Content-Type": "application/json"} if body else {}
    request = Request(url, headers={"Accept": "application/json", **note, **headers}, **letter)
    with urlopen(request, context=TLS if url.startswith("https") else None, timeout=20) as answer:
        return json.load(answer)


def basic(login: str, password: str) -> dict:
    return {"Authorization": "Basic " + base64.b64encode(f"{login}:{setting(password)}".encode()).decode()}


def thehive() -> dict[str, str]:
    people = ask(f"http{HERE}{setting('THEHIVE_PORT')}/api/v1/query", basic("maja@lindqvist.test", "THEHIVE_MAJA_PASSWORD"),
                 {"query": [{"_name": "listUser"}]})
    return {one["login"]: one["profile"] for one in people if not one.get("locked")}


def n8n() -> dict[str, str]:
    people = ask(f"http{HERE}{setting('N8N_PORT')}/api/v1/users?includeRole=true&limit=100",
                 {"X-N8N-API-KEY": setting("N8N_API_KEY")})
    return {one["email"]: one["role"].removeprefix("global:") for one in people["data"]}


def cortex() -> dict[str, str]:
    people = ask(f"http{HERE}{setting('CORTEX_PORT')}/api/organization/lindqvist/user",
                 {"Authorization": f"Bearer {setting('CORTEX_MAJA_KEY')}"})
    return {one["id"]: ", ".join(sorted(one["roles"])) for one in people if one.get("status") == "Ok"}


def misp() -> dict[str, str]:
    people = ask(f"https{HERE}{setting('MISP_PORT')}/admin/users", {"Authorization": setting("MISP_ADMIN_KEY")})
    return {one["User"]["email"]: one["Role"]["name"] for one in people if not one["User"].get("disabled")}


def wazuh() -> dict[str, str]:
    people = ask(f"https{HERE}{setting('WAZUH_DASHBOARD_PORT')}/api/v1/configuration/internalusers",
                 basic("admin", "WAZUH_INDEXER_PASSWORD"))
    return {login: ", ".join(one["backend_roles"]) or "no role of its own" for login, one in people["data"].items()}


DESKS = {"TheHive": thehive, "n8n": n8n, "Cortex": cortex, "MISP": misp, "Wazuh": wazuh}


# Part 2: compare the list with the real desk
def differences(expected: dict[str, list], real: dict[str, str]) -> list[str]:
    found = [f"{login} has a key ({right}), but isn't on our list" for login, right in real.items() if login not in expected]
    found += [f"{login} is on our list, but has no key" for login in expected if login not in real]
    found += [f"{login} should be {expected[login][1]}, but is {right}" for login, right in real.items()
              if login in expected and right != expected[login][1]]
    return found


# Part 3: the same list, for people
def table() -> str:
    lines = ["| Who | " + " | ".join(LIST["desks"]) + " |", "|---" * (len(LIST["desks"]) + 1) + "|"]
    for who, title in LIST["people"].items():
        cells = [", ".join(sorted({right for owner, right in desk.values() if owner == who})) or "-"
                 for desk in LIST["desks"].values()]
        lines.append(f"| {title} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def main() -> None:
    if sys.argv[1:] == ["--table"]:
        print(table(), end="")
        return
    wrong = asleep = 0
    for desk in sys.argv[1:] or DESKS:
        try:
            found = differences(LIST["desks"][desk], DESKS[desk]())
        except HTTPError as error:
            found = [f"the desk won't show us its keys ({error.code})"]
        except (URLError, ConnectionError, TimeoutError):
            print(f"{desk}: asleep, so nobody knows")
            asleep += 1
            continue
        wrong += len(found)
        print(f"{desk}: " + ("everybody has exactly the right key" if not found else ""), *found, sep="\n   " if found else "")
    raise SystemExit(1 if wrong else 2 if asleep else 0)


if __name__ == "__main__":
    main()

"""Ask Wazuh what it makes of some log lines, and compare the answer with what we expect.

Usage: uv run tools/logtest.py data/samples/logtest-lines.txt
"""

import argparse
import base64
import json
import ssl
from pathlib import Path
from urllib.request import Request, urlopen


# Part 1: talk to the Wazuh API.
def settings() -> dict[str, str]:
    lines = Path(".env").read_text(encoding="utf-8").splitlines()
    return dict(line.split("=", 1) for line in lines if "=" in line and not line.startswith("#"))


# The API made its own certificate, which nobody has signed. We accept that here for one reason only:
# the address is 127.0.0.1, so nothing leaves this computer.
TLS = ssl.create_default_context()
TLS.check_hostname = False
TLS.verify_mode = ssl.CERT_NONE


def call(method: str, path: str, login: str, body: dict | None = None) -> bytes:
    request = Request(
        f"https://127.0.0.1:{settings()['WAZUH_API_PORT']}{path}",
        method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": login, "Content-Type": "application/json"},
    )
    with urlopen(request, context=TLS, timeout=30) as answer:
        return answer.read()


def get_pass() -> str:
    """Show name and password once, and get a day pass (a token) for all further questions."""
    pair = f"wazuh-wui:{settings()['WAZUH_API_PASSWORD']}".encode()
    basic = "Basic " + base64.b64encode(pair).decode()
    return "Bearer " + call("POST", "/security/user/authenticate?raw=true", basic).decode()


# Part 2: one question per log line.
def ask(login: str, line: str, session: str | None) -> tuple[dict, str]:
    body = {"event": line, "log_format": "syslog", "location": "logtest"}
    if session:
        body["token"] = session
    data = json.loads(call("PUT", "/logtest", login, body))["data"]
    if "token" not in data:  # the rules or decoders themselves are broken
        raise SystemExit("\n".join(data["messages"]))
    return data, data["token"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", type=Path, help="lines like: RULE | LOG LINE")
    args = parser.parse_args()

    login, session, wrong = get_pass(), None, 0
    for row in args.file.read_text(encoding="utf-8").splitlines():
        if not row.strip() or row.startswith("#"):
            continue
        expected, line = (part.strip() for part in row.split("|", 1))
        data, session = ask(login, line, session)
        rule = data["output"].get("rule", {})
        got = rule["id"] if data["alert"] else "none"
        fields = " ".join(f"{name}={value}" for name, value in data["output"].get("data", {}).items())
        wrong += got != expected
        mark = "ok   " if got == expected else f"WRONG (expected {expected})"
        print(f"{mark} {got:>6}  level {rule.get('level', 0):>2}  {fields or 'no fields'}")
    print(f"{wrong} wrong")
    raise SystemExit(1 if wrong else 0)


if __name__ == "__main__":
    main()

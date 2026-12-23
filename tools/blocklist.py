"""Keeps the lab blocklist: a text file that no firewall reads. The rules are in docs/responders/lab-blocklist.md.

GET  /health    -> 200
POST /block     -> 200 blocked or unchanged, 403 refused (with the reason), 401 wrong token, 400 not readable
POST /unblock   -> the same, with unblocked
"""

import hmac
import ipaddress
import json
import os
from datetime import UTC, datetime, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PRACTICE = ipaddress.ip_network("203.0.113.0/24")
KEEP_OUT = {
    "one of our own machines": ipaddress.ip_network("192.0.2.0/24"),
    "a connection of our members": ipaddress.ip_network("198.51.100.0/24"),
}
APPROVERS = {"maja", "elin"}
LIFETIME = timedelta(hours=24)


def refusal(request: dict) -> str | None:
    """Rules 1 to 5. Return the reason for a no, or None if everything is in order."""
    try:
        address = ipaddress.ip_address(str(request.get("address")))
    except ValueError:
        return "that isn't one single address"
    for whose, network in KEEP_OUT.items():
        if address in network:
            return f"that's {whose}"
    if address not in PRACTICE:
        return f"only addresses from {PRACTICE} are allowed here"
    if not isinstance(request.get("case"), int):
        return "there's no case number"
    if request.get("approved_by") not in APPROVERS:
        return "nobody from the short list has approved it"
    if not request.get("requested_by"):
        return "nobody has asked for it"
    if request["approved_by"] == request["requested_by"]:
        return "the person who approves can't be the one who asks"
    return None


class Blocklist:
    """The list and its audit. Everything that happens goes through `handle` or `tidy`."""

    def __init__(self, folder: Path) -> None:
        self.file, self.audit = folder / "lab-blocklist.txt", folder / "audit.jsonl"

    def read(self) -> dict[str, dict]:
        """One line per address:  203.0.113.45  # until 2026-12-24T02:50:00+00:00, case 93"""
        entries = {}
        for line in self.file.read_text(encoding="utf-8").splitlines() if self.file.exists() else []:
            address, _, note = line.partition("  # until ")
            until, _, case = note.partition(", case ")
            entries[address] = {"until": datetime.fromisoformat(until), "case": int(case)}
        return entries

    def write(self, entries: dict[str, dict]) -> None:
        """Write a new list next to the old one, then swap. Nobody ever reads half a list."""
        new = self.file.with_suffix(".new")
        new.write_text("".join(
            f"{address}  # until {entry['until'].isoformat()}, case {entry['case']}\n"
            for address, entry in sorted(entries.items())
        ), encoding="utf-8")
        new.replace(self.file)

    def note(self, now: datetime, action: str, request: dict, result: str, reason: str | None = None) -> None:
        """The audit only ever gets longer."""
        line = {"time": now.isoformat(), "action": action}
        line |= {key: request.get(key) for key in ("address", "case", "approved_by", "requested_by")}
        line |= {"result": result} | ({"reason": reason} if reason else {})
        with self.audit.open("a", encoding="utf-8") as book:
            book.write(json.dumps(line) + "\n")

    def tidy(self, now: datetime) -> dict[str, dict]:
        """Take off whatever has run out, and return the rest."""
        entries = self.read()
        old = {address: entry for address, entry in entries.items() if entry["until"] <= now}
        if old:
            entries = {address: entry for address, entry in entries.items() if address not in old}
            self.write(entries)
            for address, entry in old.items():
                self.note(now, "expire", {"address": address, "case": entry["case"]}, "expired")
        return entries

    def handle(self, action: str, request: dict, now: datetime) -> dict:
        entries = self.tidy(now)
        if reason := refusal(request):
            self.note(now, action, request, "refused", reason)
            return {"result": "refused", "reason": reason}

        address = request["address"]
        if (address in entries) == (action == "block"):
            result = "unchanged"
        elif action == "block":
            entries[address] = {"until": now + LIFETIME, "case": request["case"]}
            result = "blocked"
        else:
            del entries[address]
            result = "unblocked"
        if result != "unchanged":
            self.write(entries)
        self.note(now, action, request, result)
        until = entries[address]["until"].isoformat() if address in entries else None
        return {"result": result, "address": address, "until": until}


def clock() -> datetime:
    return datetime.now(UTC).replace(microsecond=0)


class Door(BaseHTTPRequestHandler):
    def answer(self, status: int, content: dict) -> None:
        body = json.dumps(content).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path != "/health":
            return self.answer(404, {})
        self.server.blocklist.tidy(clock())    # Docker asks every 30 seconds: a good moment to tidy up
        self.answer(200, {"status": "ok"})

    def do_POST(self) -> None:
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path not in ("/block", "/unblock"):
            return self.answer(404, {})
        if not hmac.compare_digest(self.headers.get("Authorization", ""), f"Bearer {os.environ['BLOCKLIST_TOKEN']}"):
            return self.answer(401, {"result": "refused", "reason": "wrong token"})
        try:
            request = dict(json.loads(body))
        except (ValueError, TypeError):
            return self.answer(400, {"result": "refused", "reason": "not readable"})
        answer = self.server.blocklist.handle(self.path[1:], request, clock())
        self.answer(403 if answer["result"] == "refused" else 200, answer)

    def log_message(self, *args) -> None:
        """Stay quiet: the audit is the only diary."""


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), Door)    # one after the other, never two at once
    server.blocklist = Blocklist(Path("/list"))
    server.serve_forever()

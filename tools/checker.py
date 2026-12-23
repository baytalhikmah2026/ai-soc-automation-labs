"""The front desk as a service: n8n sends an alert, the answer says whether it fits the contract.

GET  /health    -> 200
POST /validate  -> 200 fits, 422 does not fit (with the reasons), 400 not readable
POST /draft     -> a checked draft of the AI for {alert, case_number}, or the reason why there is none
POST /note      -> what the reviewer decided, and the text for the case if it was a yes
"""

import html
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import ai_log
from review import decide, sheet
from triage import draft
from validate import problems


def check(body: bytes) -> tuple[int, dict]:
    """Return the status code and the answer for one alert."""
    try:
        alert = json.loads(body)
    except ValueError:
        return 400, {"valid": False, "problems": ["not readable as JSON"]}
    found = problems(alert)
    return (422 if found else 200), {"valid": not found, "problems": found}


def ask_for_draft(body: bytes) -> tuple[int, dict]:
    ticket = json.loads(body)
    result = draft(ticket["alert"])
    ai_log.write(ai_log.line(result["status"], result, ticket["case_number"]))
    if result["draft"]:
        # It becomes a web page, and an attacker may have chosen a file name with HTML in it
        result["sheet"] = html.escape(sheet(ticket["alert"], result), quote=False)
    return 200, result


def take_the_decision(body: bytes) -> tuple[int, dict]:
    ticket = json.loads(body)
    outcome = decide(ticket["alert"], ticket["result"], ticket["form"])
    ai_log.write(ai_log.line(outcome["event"], ticket["result"], ticket["case_number"],
                             reviewer=outcome["reviewer"], reason=outcome["reason"]))
    return 200, outcome


ROUTES = {"/validate": check, "/draft": ask_for_draft, "/note": take_the_decision}


class Desk(BaseHTTPRequestHandler):
    def answer(self, status: int, content: dict) -> None:
        body = json.dumps(content).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        self.answer(200, {"status": "ok"}) if self.path == "/health" else self.answer(404, {})

    def do_POST(self) -> None:
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path not in ROUTES:
            return self.answer(404, {})
        try:
            self.answer(*ROUTES[self.path](body))
        except (KeyError, TypeError, ValueError) as error:
            self.answer(400, {"problems": [f"{type(error).__name__}: {error}"]})

    def log_message(self, *args) -> None:
        """Stay quiet: alerts don't belong in a log."""


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8000), Desk).serve_forever()

"""The front desk as a service: n8n sends an alert, the answer says whether it fits the contract.

GET  /health    -> 200
POST /validate  -> 200 fits, 422 does not fit (with the reasons), 400 not readable
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from validate import problems


def check(body: bytes) -> tuple[int, dict]:
    """Return the status code and the answer for one alert."""
    try:
        alert = json.loads(body)
    except ValueError:
        return 400, {"valid": False, "problems": ["not readable as JSON"]}
    found = problems(alert)
    return (422 if found else 200), {"valid": not found, "problems": found}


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
        self.answer(*check(body)) if self.path == "/validate" else self.answer(404, {})

    def log_message(self, *args) -> None:
        """Stay quiet: alerts don't belong in a log."""


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8000), Desk).serve_forever()

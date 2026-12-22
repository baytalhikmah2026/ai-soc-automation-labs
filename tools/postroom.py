"""Knock at n8n's door with the right token. Used by the other tools."""

import json
import urllib.error
import urllib.request
from pathlib import Path


def setting(name: str) -> str:
    """Read one value from .env."""
    for line in Path(".env").read_text(encoding="utf-8").splitlines():
        if line.startswith(f"{name}="):
            return line.split("=", 1)[1]
    raise SystemExit(f"{name} is missing in .env. Run: bash tools/sync-env.sh")


def send(url: str, body: bytes | None = None) -> tuple[int, object]:
    """Send a body, or only ask when there is none. Return the status code and the answer."""
    request = urllib.request.Request(url, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {setting('N8N_WEBHOOK_TOKEN')}",
    })
    try:
        with urllib.request.urlopen(request, timeout=60) as answer:
            return answer.status, json.loads(answer.read() or b"null")
    except urllib.error.HTTPError as error:
        return error.code, None
    except OSError:
        return 0, None

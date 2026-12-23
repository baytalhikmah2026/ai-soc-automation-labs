"""Asks MISP a question from Python. The other MISP tools borrow it.

    from mispapi import misp
    event = misp("tomas", "GET", "events/view/1")
"""

import json
import ssl
import urllib.error
import urllib.request
from pathlib import Path

from postroom import setting

ROOT = Path(__file__).resolve().parents[1]


class MispSaysNo(Exception):
    """MISP has answered, and the answer is no."""


def misp(who, method, path, body=None):
    request = urllib.request.Request(
        f"https://localhost:{setting('MISP_PORT')}/{path}",
        data=None if body is None else json.dumps(body).encode(),
        method=method,
        headers={
            "Authorization": setting(f"MISP_{who.upper()}_KEY"),
            "Accept": "application/json",
            "Content-Type": "application/json",
        },
    )
    # We trust our own certificate, and only that one
    trust = ssl.create_default_context(cafile=ROOT / "compose/misp/private/cert.pem")
    try:
        with urllib.request.urlopen(request, context=trust, timeout=60) as answer:
            return json.load(answer)
    except urllib.error.HTTPError as error:
        text = error.read().decode(errors="replace")
        try:
            text = json.loads(text).get("errors") or json.loads(text).get("message")
        except ValueError:
            text = text[:200]
        raise MispSaysNo(f"{error.code}: {text}") from None
    except urllib.error.URLError as error:
        raise SystemExit(f"MISP doesn't answer ({error.reason}). Is it awake? docker compose --profile cti up -d --wait") from None

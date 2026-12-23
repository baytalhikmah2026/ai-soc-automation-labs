# Lab 59 Stretch Challenge: solution

Goal: check the watchlist against the board, with MISP's own Python library.

```bash
uv run --with pymisp==3.0.0 python - <<'PY'
from pathlib import Path

from pymisp import PyMISP

env = dict(line.split("=", 1) for line in Path(".env").read_text().splitlines() if "=" in line and line[0] != "#")
board = PyMISP(f"https://localhost:{env['MISP_PORT']}", env["MISP_N8N_KEY"], ssl="compose/misp/private/cert.pem")

released = board.search("attributes", tags=['workflow:state="release"'], to_ids=True, published=True, pythonify=True)
watched = "".join(path.read_text() for path in Path("cti/watchlists").iterdir())
for line in released:
    print(f"{'watched' if line.value in watched else 'MISSING':<8} {line.type:<9} {line.value[:44]}")
PY
```

```text
watched  ip-src    203.0.113.45
MISSING  email-src service@lindqvist-payout.test
watched  domain    lindqvist-payout.test
watched  url       https://lindqvist-payout.test/confirm
MISSING  sha256    85aa2dd07d06fb894acacaca4dc8d156750d94605de2
watched  domain    lindqvist-members.test
```

PyMISP turns every answer into objects, so you can write `line.value` instead of `line["value"]`. `ssl` gets our own certificate, so the check stays switched on.

Two lines are missing, and both are right: we have no list for senders and none for file hashes, because no rule asks for them yet. A list that nobody reads would only look like protection.

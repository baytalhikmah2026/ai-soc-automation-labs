# Lab 25 Stretch Challenge: solution

Goal: `/health` also names the contract version.

In `tools/checker.py`, bring the schema over and take the version out of it:

```python
from validate import SCHEMA, problems

CONTRACT = SCHEMA["properties"]["schema_version"]["const"]
```

`const` is JSON Schema's word for "this one value and no other". Then use it in the answer:

```python
    def do_GET(self) -> None:
        if self.path == "/health":
            self.answer(200, {"status": "ok", "contract": CONTRACT})
        else:
            self.answer(404, {})
```

The service reads its program when it starts, so it needs a restart:

```bash
docker compose restart checker
docker exec lq-checker python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:8000/health').read().decode())"
```

```text
{"status": "ok", "contract": "1.0"}
```

You can keep this change; nothing in the course depends on the old answer.

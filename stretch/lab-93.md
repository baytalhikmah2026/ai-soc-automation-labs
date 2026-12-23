# Lab 93, Stretch: the whole post room in the suitcase

```bash
SERVICES=$(docker compose --profile soar config --services)
uv run python tools/offline.py pack $SERVICES
du -ch offline/*.tar | tail -1
uv run python tools/offline.py check
```

```text
offline/mailpit.tar: 15 MB
offline/n8n.tar: 322 MB
offline/n8n-runners.tar: 193 MB
offline/wiremock.tar: 128 MB
offline/caddy.tar: 25 MB
offline/checker.tar: 50 MB
700M	total
6 packed, and every one is as it was.
```

Without quotation marks around `$SERVICES`, on purpose: every name should be a word of its own.

`offline/project.bundle` comes on top, and so does everything under `more` in the list. If you want to carry the suitcase
to another computer, take the three parts with you: the archives, the list (it's in Git, so in the bundle), and the keys
from your password manager, by another way.

**For the whole house** the same line works with `--profile '*'`. Please plan about 34 GB on the disk before you start,
and use another drive.

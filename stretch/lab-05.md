# Lab 5 Stretch Challenge: solution

Goal: show which secrets exist, without showing any of them.

```bash
grep -E 'PASSWORD|KEY|TOKEN' .env | sed -E 's/=.*/=(hidden)/'
```

```text
WAZUH_INDEXER_PASSWORD=(hidden)
WAZUH_API_PASSWORD=(hidden)
N8N_ENCRYPTION_KEY=(hidden)
N8N_RUNNERS_AUTH_TOKEN=(hidden)
```

Why it works: `grep -E` keeps the lines that contain one of the three words. `sed` then replaces
everything from the first `=` to the end of the line, so the value never reaches the screen.
This is a small version of what you will build for the AI in Module 7: remove the sensitive part
first, then pass on the rest.

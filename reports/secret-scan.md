# Secret scan

- **Date:** 2026-12-23
- **Looked at:** all commits up to `lab-78` (78 commits), with gitleaks 8.30.1 and our own rule in `.gitleaks.toml`
- **Found:** nothing
- **By:** Tomas Berg

## Known exceptions

One, and it's in `.gitleaks.toml` with its reason: `curl -u "name:$VARIABLE"` looks like a password, but it's only the
name of a variable.

## What this scan can't see

- `.env` and `compose/wazuh/private/`. They aren't in Git, and that's on purpose. They come up in the secrets inventory.
- Passwords in n8n, TheHive, Cortex and MISP. Each of them keeps its own.
- Passwords that look like ordinary words.
- Keys and tokens made only of digits and letters, if they stand somewhere without a telling name.

## If it ever finds something

1. **Change the password first.** Everything else can wait: from now on, somebody may know it.
2. Check who used it, and since when.
3. Only then tidy up the history, if it's worth it. A copy may be anywhere by now.
4. Write down how it got in, and close that way.

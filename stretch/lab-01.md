# Lab 1 Stretch Challenge: solution

Goal: one command that prints the label of every folder.

```bash
tail -n 1 */README.md
```

```text
==> compose/README.md <==
How each service of the SOC platform starts.

==> data/README.md <==
Made-up alerts to practise with. No real people, members or addresses.

==> docs/README.md <==
Decisions, runbooks and policies.

==> reports/README.md <==
Incident reports and the scoreboard: the portfolio of this project.

==> schemas/README.md <==
The forms our data must fit.

==> tools/README.md <==
Small helper programs.
```

Why it works: the shell replaces `*/README.md` with every `README.md` that sits exactly one
folder down, and `tail -n 1` prints the last line of each. With more than one file, `tail`
adds the file name above each answer, which is what makes the list readable.

# Runbook: a changed file or an odd name

**For** a file fingerprint (`hash`) or a name in a link (`domain`) in a case

**Why it matters:** a payout file with another account number, or a login page that only looks like ours.

## A file

1. Is the fingerprint complete? Run `ValidateObservable`. `invalid` means: copy it again, don't go on.
2. Is it the right content? Compare it with `data/known-files.sha256`: `sha256sum -c data/known-files.sha256`.
3. `FAILED`: ask the owner of the pension system for the original. Don't repair the file yourself.

## A name

1. Run `ValidateObservable`. `suspicious` means: there are letters in the name that only look like normal ones.
2. `valid` means: it's a possible name. Not more. Read it yourself, part by part, from the right to the left.
3. Is it ours? Ours are `lindqvist.test` itself, or end in `.lindqvist.test`, with the dot. `evil-lindqvist.test` isn't ours.

## Never

- Don't open the link, and don't look the name up on the internet (PAP).
- Don't change `known-files.sha256` so that the check turns green. New fingerprints come from the pension system.

## Close

Write down what was compared with what, and when.

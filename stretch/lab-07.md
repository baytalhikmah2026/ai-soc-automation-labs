# Lab 7 Stretch Challenge: solution

Goal: when an observable has the type `url`, its value must start with `http://` or `https://`.

In `schemas/alert.schema.json`, inside `$defs` → `observable`, the rule for `ip` uses `if` and
`then`. A second rule needs its own `if`, so we put it in a list called `allOf` ("all of these
must hold"). Add a comma after the closing brace of `then`, and below it:

```json
"allOf": [
  {
    "if": { "properties": { "type": { "const": "url" } } },
    "then": { "properties": { "value": { "pattern": "^https?://" } } }
  }
]
```

Try it with a value that isn't a web address, and with one that is:

```bash
uvx check-jsonschema@0.40.0 --check-metaschema schemas/alert.schema.json
jq '.observables += [{"type":"url","value":"just some words","role":"related"}]' \
  data/samples/payout-test.json > tmp/try.json
fits tmp/try.json
jq '.observables += [{"type":"url","value":"https://portal.lindqvist.test/login","role":"related"}]' \
  data/samples/payout-test.json > tmp/try.json
fits tmp/try.json
```

The first one is refused with `'just some words' does not match '^https?://'`, the second is `ok`.

The later labs don't need this rule. Go back with `git restore schemas/alert.schema.json`.

# Stretch solution, Lab 63: phone numbers

First the practice lines, at the end of `ai/samples/redaction.jsonl`:

```json
{"text": "Member called from 070-174 06 05 about the payout", "gone": ["174 06 05"], "stays": "about the payout"}
{"text": "Call back on +46 70 174 06 05, case LQ-20261118-0165", "gone": ["174 06 05"], "stays": "LQ-20261118-0165"}
```

`uv run pytest -q tests/test_redact.py` now fails twice. That's how it should be: the test comes first, the rule second.

Then the new kind in `tools/redact.py`, above `ADDRESS`:

```python
    "PHONE": r"(?<![\w-])(?:\+46|0)(?:[ -]?\d){7,10}(?!\d)",
```

In words: `+46` or a `0`, then seven to ten digits, with a space or a dash between them if somebody likes that. The part
in front, `(?<![\w-])`, says: there mustn't be a letter, a digit or a dash directly before it. Without it, the marker
would cover pieces of our own case numbers and dates.

`COMES_BACK` stays as it is. A phone number belongs to a person, so it remains covered in the note, too.

`test_the_whole_night_is_clean` proves that you haven't covered too little. Have a look at one alert as well, to be sure
that you haven't covered too much:

```bash
uv run python tools/redact.py payout-login-ok
```

(The two numbers come from a range that the Swedish authority keeps free for films and books.)

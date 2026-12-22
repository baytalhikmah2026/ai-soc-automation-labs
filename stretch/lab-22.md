# Lab 22 Stretch Challenge: solution

Goal: the message also says which shift is on duty.

In the node **Write the message**, one more line inside `json`:

```js
const { service, wish, run } = $input.first().json;

return [
  {
    json: {
      message: `${service} is alive. ${wish}`,
      run,
      shift: DateTime.now().hour < 6 ? "night" : "day",
      checked_at: DateTime.utc().toISO(),
    },
  },
];
```

```text
shift   day
```

- `DateTime.now()` is the time in your own zone, the one from `TZ` in `.env`; `.hour` is a number from 0 to 23.
- `question ? a : b` is JavaScript's short way to say "if yes, take a, otherwise b".
- From 00:00 to 05:59 it's Priya's shift. At 06:00 sharp the hour is 6, and 6 isn't smaller than 6, so the day begins.

To see the night without staying up, write `< 24` for one run: every hour is smaller than 24.
The course goes on without the shift, so take the line out again, or import `workflows/n8n/lq-hello.json`.

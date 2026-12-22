# Lab 24 Stretch Challenge: solution

Goal: the source port as one more observable.

One more line in part 4 of `Normalise`:

```js
  { type: "other", value: data.srcport, role: "source-port" },
```

The contract knows `ip`, `domain`, `hostname`, `url`, `hash`, `filename`, `mail`, `user-agent`, `user` and
`other`. A port fits none of the first nine, so it's `other`, and `role` says what it means. Alerts without a
port aren't touched: the `filter` at the end throws out lines without a value.

```text
type    other
value   40122
role    source-port
```

Take the line out again before you go on (or don't publish it). A source port is a random number that changes
with every try. In Lab 27 we compare alerts by what was seen, and with this line no two would ever be equal.

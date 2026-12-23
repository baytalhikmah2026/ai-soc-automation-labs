# Fire drill plan: the lab blocklist

A responder writes one address on a list, or takes it off again. The list is a text file in this project. No firewall
reads it. If the drill goes well for long enough, somebody can decide about a real one.

## Who does what

| Step | Who | Where you can see it later |
|---|---|---|
| Asks for it | the analyst, for example Tomas | decision note in the case |
| Approves it | Maja or Elin, never the person who asks | note in the task "Get a named approval …", and the tag `approved-by:maja` on the address |
| Presses the button | the analyst | "Responder Reports" at the address |
| Compares it with the rules | the house rules, `policies/response.rego` | the number under `decision` in `audit.jsonl` |
| Writes the list | the blocklist service, nobody else | `lab-blocklist.txt` and `audit.jsonl` |

Elin's account may only read. If she approves, the analyst writes down her words with the time, and sets
`approved-by:elin` for her.

## Six rules

1. **One address at a time.** No networks, no names.
2. **Only the practice network `203.0.113.0/24`.** Never our own machines (`192.0.2.0/24`), never the connections of
   our members (`198.51.100.0/24`), never the rest of the world.
3. **No action without a case number.**
4. **No action without an approval** by somebody on the short list in `policies/people.json`.
5. **Four eyes.** Whoever presses the button can't be the one who approved.
6. **After 24 hours, an entry ends by itself.** If it's still needed, somebody has to want it again.

## The way back

"Remove" follows the same rules, and the same approval covers it: whoever approves putting an address on the list
also approves taking it off. Nothing is erased. The list gets shorter, the audit gets longer.

## If something goes wrong

| What happens | What we do |
|---|---|
| The service doesn't answer | The responder reports a failure. Nothing has been blocked, and nobody may assume otherwise. |
| The house rules don't answer | The answer is no, also for taking an address off. `docker compose --profile enrich up -d --wait` brings them back. |
| Someone presses twice | Second answer: "already on the list". One entry, no harm. |
| The wrong address is on the list | Remove it first, look for the reason afterwards. |
| A rule says no | The refusal goes into the audit, too. Many refusals are a reason to talk to each other. |

## What this plan can't do

The approval is a tag. Everybody who may work on the case can set it, and the responder only sees who changed the
address *last*, not who set the tag. So this protects against mistakes, not against a dishonest colleague. The house rules don't change that:
they check what's written on the note, not who wrote it.

The tag doesn't run out either. As long as it's there, the same address can go on the list again. So take it off when
the drill is over.

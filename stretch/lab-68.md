# Stretch solution, Lab 68: a kind reminder

Save your lab first. Then change `lq-ai-draft` in n8n:

| Box | Type | Settings |
|---|---|---|
| `Read and decide` | (changed) | Limit Wait Time: after **3** hours |
| `Nobody yet?` | **If** | `{{ $json['Your decision'] === undefined }}` is true |
| `Remind them` | **Send Email** | a copy of `Tell the reviewers`, subject `Still waiting: AI draft for case #{{ $('A new case').first().json.case_number }}` |
| `Read it now` | **Wait** | a copy of `Read and decide`, Limit Wait Time: after **5** hours |

And the lines:

```text
Read and decide -> Nobody yet?
                     true  -> Remind them -> Read it now -> Write the note
                     false ----------------------------- -> Write the note
```

For a test, set both waiting times to **2 minutes** (with only one minute, the second form can miss your answer), press **Publish** and knock:

```bash
bash tools/knock.sh 6803 payout-login-ok
```

What happens in each case:

| You do | What comes of it |
|---|---|
| answer the first mail | the note is in the case, and nobody gets a reminder |
| answer the second mail | the note is in the case |
| nothing at all | two mails, and nothing gets into the case |

Both mails belong to the same draft. As soon as somebody has answered it, nobody can answer it a second time.

**Why doesn't the gate have to change?** `decide` never asks *why* there's no answer. No decision is a no, after three hours and after eight. A reminder may make things more comfortable. It must never make them easier.

Afterwards, set the times to 3 and 5 hours again, or bring the old workflow back:

```bash
git restore workflows/n8n/lq-ai-draft.json
```

and import it again in n8n.

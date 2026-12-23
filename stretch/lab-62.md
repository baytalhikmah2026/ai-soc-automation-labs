# Stretch solution, Lab 62: give the dice back

```bash
docker compose exec -T checker python - <<'PY'
import json, os, urllib.request


def once(temperature: float, seed: int) -> str:
    question = {
        "model": os.environ["OLLAMA_MODEL"], "stream": False,
        "messages": [{"role": "user", "content": "A login on a server at night. What should I check first? One short sentence."}],
        "options": {"temperature": temperature, "seed": seed, "num_predict": 60},
    }
    request = urllib.request.Request("http://ollama:11434/api/chat", json.dumps(question).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["message"]["content"]


for temperature in (0, 1):
    answers = [once(temperature, seed) for seed in (1, 2, 3)]
    print(f"\ntemperature {temperature}: {len(set(answers))} different answers")
    for answer in answers:
        print(" -", answer)
PY
```

```text
temperature 0: 2 different answers
 - Check the authentication logs for unauthorized login attempts or suspicious activity.
 - Check the authentication logs for unauthorized or suspicious login attempts.
 - Check the authentication logs for unauthorized or suspicious login attempts.

temperature 1: 2 different answers
 - Check the authentication logs for unauthorized or suspicious login attempts.
 - Check the login logs for unauthorized or suspicious access attempts.
 - Check the authentication logs for unauthorized or suspicious login attempts.
```

Your sentences will be different ones, and perhaps the number, too.

**Surprise: even without dice, one answer was different!** `temperature: 0` always takes the most likely next piece. But
sometimes two pieces are almost equally likely, and then a tiny rounding difference in the processor decides. So 0 means
"as steady as possible", and not "exactly the same every time".

For a triage note, you want 0. Two people who ask about the same alert should get the same answer, as far as that's
possible. For ideas, names or a birthday poem, turn the temperature up.

What you should take with you: never build anything that only works if the AI uses the very same words twice. In Lab 65,
you'll check the *content* of an answer instead.

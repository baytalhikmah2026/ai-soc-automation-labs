// The case desk has answered, or not. What now?
const MAX_ATTEMPTS = 5;
const TEMPORARY = [408, 429, 500, 502, 503, 504];

// Several letters may come back at once: the worst answer counts
const answers = $input.all().map((item) => item.json);
const good = ({ statusCode }) => statusCode >= 200 && statusCode < 300;
const { statusCode, headers = {} } = answers.find((answer) => !good(answer)) ?? answers[0];
const attempt = $runIndex + 1;

let decision = "give up";
if (good({ statusCode })) {
  decision = "done";
} else if ((!statusCode || TEMPORARY.includes(statusCode)) && attempt < MAX_ATTEMPTS) {
  decision = "try again";
}

// 2, 4, 8, 16 seconds and a little bit of chance. A wish of the other side comes first
const wish = Number(headers["retry-after"]);
const pause = wish > 0 ? Math.min(wish, 60) : Math.min(2 ** attempt, 30) + Math.random();

return [{ json: { decision, attempt, status_code: statusCode ?? null, wait_seconds: Number(pause.toFixed(1)) } }];

// The same thing within the same hour gets the same key
const WINDOW_MINUTES = 60;

const { createHash } = require("crypto");
const alert = $input.first().json;

const window = Math.floor(DateTime.fromISO(alert.timestamp).toMillis() / (WINDOW_MINUTES * 60000));
const seen = alert.observables.map((o) => `${o.type}=${o.value}`).sort();
const text = [alert.source, alert.rule.id, alert.asset.name, ...seen, window].join("|");

return [{ json: { ...alert, dedup_key: createHash("sha256").update(text).digest("hex") } }];

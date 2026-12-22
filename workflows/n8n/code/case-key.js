// The same story gets the same key: same rule, same machine, same source. The time doesn't matter
const { createHash } = require("crypto");
const alert = $input.first().json;

// Who is it? The source address, or the account if there is no address
const who =
  alert.observables.find((o) => o.type === "ip" && o.role === "source") ??
  alert.observables.find((o) => o.type === "user");

const text = [alert.rule.id, alert.asset.name, who?.value ?? "nobody"].join("|");
return [{ json: { case_key: createHash("sha256").update(text).digest("hex").slice(0, 16) } }];

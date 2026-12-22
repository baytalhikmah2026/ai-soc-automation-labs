// An alert comes in, a mail for the analysts goes out. It only informs, it never acts
const alert = $input.first().json;

const HOW_SOON = { critical: "now", high: "now", medium: "this shift" };
const howSoon = HOW_SOON[alert.severity] ?? "please sort by hand";

// Data of members stays in the systems. A mail travels too far
const seen = alert.member_data
  ? ["(member data: look it up in Wazuh)"]
  : alert.observables.map((o) => `${o.type} (${o.role}): ${o.value}`);

const text = [
  "DRAFT. No action has been taken.",
  "",
  `What:    ${alert.title}`,
  `Where:   ${alert.asset.name} (${alert.asset.id})`,
  `When:    ${alert.timestamp}`,
  `Rule:    ${alert.rule.id}, level ${alert.rule.level ?? "?"}`,
  "",
  "Seen:",
  ...seen.map((line) => `  - ${line}`),
  "",
  `Case number: ${alert.correlation_id}`,
].join("\n");

return [{ json: { subject: `[${alert.severity}, ${howSoon}] ${alert.title}`, text } }];

// Wazuh's alert comes in, an alert in the form of our contract goes out
const wazuh = $input.first().json.body;
const { rule, agent, data = {}, syscheck = {} } = wazuh;

// 1. Which machine? The log line knows it better than the agent
const ASSETS = {
  "payout-01": ["LQ-SRV-001", "192.0.2.10"],
  "portal-01": ["LQ-SRV-002", "192.0.2.20"],
  "files-01": ["LQ-SRV-003", "192.0.2.30"],
  "monitor-01": ["LQ-SRV-004", "192.0.2.40"],
};
const machine = wazuh.predecoder?.hostname ?? agent.name;
const [assetId, assetIp] = ASSETS[machine] ?? ["not-in-the-list", "0.0.0.0"];

// 2. Which rule? Our names from the report of Lab 20, and a fallback for all others
const RULES = {
  100101: "payout-login-failed",
  100133: "payout-login-ok",
  100100: "payout-file-changed",
  100121: "payout-file-changed",
  100110: "member-login-failed",
  5402: "admin-command",
  5403: "admin-command",
};
if (machine === "payout-01") {
  RULES[5760] = "payout-login-failed";
  RULES[5715] = "payout-login-ok";
}
const ruleId = RULES[rule.id] ?? `wazuh-${rule.id}`;

// 3. How bad? The same limits as in our alert generator
const severity =
  rule.level >= 15 ? "critical" : rule.level >= 12 ? "high" : rule.level >= 7 ? "medium" : "low";

// 4. What was seen? Empty fields are left out
const observables = [
  { type: "ip", value: data.srcip, role: "source" },
  { type: "user", value: data.srcuser ?? data.dstuser, role: "account" },
  { type: "filename", value: data.file ?? syscheck.path ?? data.command?.split(" ")[0], role: "related" },
  { type: "hash", value: syscheck.sha256_after, role: "related" },
].filter((seen) => seen.value);

// 5. A member number has no business in a title
const title = rule.description.replace(/LPM-\d{6}/g, "of a member").slice(0, 200);

const time = DateTime.fromISO(wazuh.timestamp).toUTC();
const alert = {
  schema_version: "1.0",
  correlation_id: `LQ-${time.toFormat("yyyyMMdd")}-${$execution.id.padStart(4, "0")}`,
  alert_id: wazuh.id,
  source: "wazuh",
  timestamp: time.toISO(),
  received_at: DateTime.utc().toISO(),
  title,
  severity,
  rule: { id: ruleId, name: title, level: rule.level, groups: rule.groups },
  mitre: (rule.mitre?.id ?? []).slice(0, 1).map((id) => ({
    technique_id: id,
    tactic: rule.mitre.tactic[0].toLowerCase().replaceAll(" ", "-"),
  })),
  asset: { name: machine, id: assetId, ip: assetIp },
  observables,
  member_data: machine === "portal-01" || observables.some((seen) => /^LPM-\d{6}$/.test(seen.value)),
  synthetic: false,
  raw: { full_log: wazuh.full_log, wazuh_rule_id: rule.id, wazuh_alert_id: wazuh.id },
};

return [{ json: alert }];

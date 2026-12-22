// An alert comes in, a filled-in form for TheHive goes out. No verdict, no DORA class: a person decides
const alert = $("The alert").first().json;

const SEVERITY = { low: 1, medium: 2, high: 3, critical: 4 };
// Guessed passwords and stolen logins (ATT&CK) get the form from Lab 33
const attack = alert.mitre?.some((m) => /^T(1110|1078)(\.|$)/.test(m.technique_id));
const TEMPLATE = "credential-attack";

const form = {
  title: `${alert.title} (${alert.asset.name})`,
  description: [
    `**Where:** ${alert.asset.name} (${alert.asset.id})`,
    `**When:** ${alert.timestamp}`,
    `**Rule:** ${alert.rule.id}, level ${alert.rule.level ?? "?"}: ${alert.rule.name}`,
    "",
    "Opened by n8n. Nothing has been decided or blocked.",
  ].join("\n"),
  severity: SEVERITY[alert.severity],
  startDate: Date.parse(alert.timestamp),
  tags: [
    `lq:${alert.correlation_id}`,
    `lq-key:${$("Which story is it?").first().json.case_key}`,
    ...(attack ? [TEMPLATE] : []),
  ],
  customFields: {
    "correlation-id": alert.correlation_id,
    "member-data": alert.member_data,
    "dora-class": null,
  },
};
if (attack) {
  form.caseTemplate = TEMPLATE;
} else {
  // No form for this kind of alert: two questions that always fit
  form.tasks = [
    { group: "1 Look", title: "Check the evidence", description: "Read the alert in Wazuh. What happened, and is it over?" },
    { group: "2 Decide", title: "Attack, mistake or our own fault?", description: "Write down what you decided, and why.", mandatory: true },
  ];
}

return [{ json: form }];

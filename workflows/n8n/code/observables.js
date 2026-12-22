// The case is there. Everything that belongs into it goes out, one letter for each thing
const alert = $("The alert").first().json;

// Our own case first, otherwise the open case of the same story
const own = `lq:${alert.correlation_id}`;
const found = [$input.first().json.body].flat();
const theCase = found.find((c) => c.tags.includes(own)) ?? found[0];

const letters = [];

// A known story knocks again: a note for the analyst. Nothing they wrote is changed
if (!theCase.tags.includes(own)) {
  letters.push({
    path: "comment",
    body: { message: `Again: ${alert.correlation_id}, ${alert.timestamp}, severity ${alert.severity}.` },
  });
}

// TheHive has no type for accounts: they become "other" with a tag
const TYPES = { user: { dataType: "other", tags: ["account"] } };

const facts = [
  { type: "hostname", value: alert.asset.name, role: "machine" },
  ...alert.observables,
];

for (const { type, value, role } of facts) {
  const { dataType, tags } = TYPES[type] ?? { dataType: type, tags: [] };
  // A member's number stays inside the fund, and nobody may send it to a service outside
  const member = alert.member_data && type === "user";
  letters.push({
    path: "observable",
    body: {
      dataType,
      data: [value],
      message: `From the alert (${role})`,
      tags: member ? [...tags, "member-data"] : tags,
      tlp: member ? 3 : 2,
      pap: member ? 3 : 2,
    },
  });
}

return letters.map((letter) => ({ json: { case_id: theCase._id, ...letter } }));

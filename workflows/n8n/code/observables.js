// The case is there. One item per fact goes out, ready for TheHive
const alert = $("The alert").first().json;
const theCase = [$input.first().json.body].flat()[0];

// TheHive has no type for accounts: they become "other" with a tag
const TYPES = { user: { dataType: "other", tags: ["account"] } };

const facts = [
  { type: "hostname", value: alert.asset.name, role: "machine" },
  ...alert.observables,
];

return facts.map(({ type, value, role }) => {
  const { dataType, tags } = TYPES[type] ?? { dataType: type, tags: [] };
  // A member's number stays inside the fund, and nobody may send it to a service outside
  const member = alert.member_data && type === "user";
  return {
    json: {
      case_id: theCase._id,
      fact: {
        dataType,
        data: [value],
        message: `From the alert (${role})`,
        tags: member ? [...tags, "member-data"] : tags,
        tlp: member ? 3 : 2,
        pap: member ? 3 : 2,
      },
    },
  };
});

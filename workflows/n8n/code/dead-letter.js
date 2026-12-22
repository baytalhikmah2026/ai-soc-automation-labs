// Two kinds of letters arrive here: known ones with an alert, and accidents without one
const input = $input.first().json;
const now = DateTime.utc();

const letter = input.stage
  ? { ...input }
  : {
      stage: "unexpected",
      reason: String(input.execution?.error?.message ?? "unknown").slice(0, 200),
      workflow: input.workflow?.name,
      execution_id: input.execution?.id,
      alert: null,
    };

// The number comes from outside. Only a real one may become part of a file name
const number = letter.alert?.correlation_id;
const name = /^LQ-[0-9]{8}-[0-9]{4,6}$/.test(number) ? number : "no-number";

return [
  {
    json: {
      dead_letter_version: "1.0",
      at: now.toISO(),
      ...letter,
      reason: String(letter.reason).replace(/LPM-\d{6}/g, "(member)"),
      file: `${name}-${letter.execution_id ?? now.toMillis()}.json`,
    },
  },
];

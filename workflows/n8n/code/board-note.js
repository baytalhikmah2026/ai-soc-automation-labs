// The noticeboard has answered, or not. Three outcomes, and they mean three different things
const MODEL = "Lindqvist indicator ageing";
const { case_id, values } = $("What to ask").first().json;
const { statusCode, body } = $input.first().json;
const hits = body?.response?.Attribute;

const asked = values.join(", ");
const lines = [];

if (statusCode !== 200 || !Array.isArray(hits)) {
  lines.push(`Noticeboard: no answer (${statusCode ?? "not reached"}). Please look yourself: ${asked}`);
} else if (hits.length === 0) {
  lines.push(`Noticeboard: nothing found about ${asked}.`, "", "That doesn't mean harmless. It means that nobody has written it down.");
} else {
  lines.push(`Noticeboard: ${hits.length} known`, "");
  for (const { value, Event, Tag = [], decay_score = [] } of hits) {
    const score = decay_score.find(({ DecayingModel }) => DecayingModel.name === MODEL);
    const labels = Tag.map(({ name }) => name).filter((name) => /^(tlp|PAP):/.test(name));
    const fresh = score ? `score ${Math.round(score.score)}${score.decayed ? ", expired" : ""}` : "no score";
    lines.push(`- ${value}: ${Event.info} (${[fresh, ...labels].join(", ")})`);
  }
  lines.push("", "This is a hint, not a verdict. Nothing has been decided or blocked.");
}

return [{ json: { case_id, message: lines.join("\n") } }];

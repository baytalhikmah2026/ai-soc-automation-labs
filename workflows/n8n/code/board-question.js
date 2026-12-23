// A new case is open. What could the noticeboard know about it?
const alert = $("The alert").first().json;
const { statusCode, body } = $input.first().json;

// No new case, no question
if (statusCode !== 201) return [];

// Only things, never people: an account name has no business on another system
const ASK = ["ip", "domain", "url", "mail", "hash", "filename"];
const values = alert.observables.filter(({ type }) => ASK.includes(type)).map(({ value }) => value);
if (values.length === 0) return [];

return [{ json: { case_id: body._id, values: [...new Set(values)] } }];

// A new case is open. Is it worth a draft? Only urgent ones: a tired reviewer clicks without reading
const alert = $("The alert").first().json;
const { statusCode, body } = $input.first().json;

// The same list as drafts_for in ai/boundary.json. A test compares the two
const DRAFTS_FOR = ["high", "critical"];

if (statusCode !== 201 || !DRAFTS_FOR.includes(alert.severity)) return [];

return [{ json: { case_id: body._id, case_number: body.number, alert } }];

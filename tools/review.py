"""The tray between the AI and the case: what a reviewer sees, and what comes out when they've decided."""

from redact import BOUNDARY, leaks, restore


def sheet(alert: dict, result: dict) -> str:
    """The draft as a page for our own people: addresses and machines are readable, members stay covered."""
    draft = result["draft"]
    lines = [draft["summary"], "", "What it's based on:"]
    lines += [f"- {proof['field']}: {proof['quote']}" for proof in draft["evidence"]]
    if draft["missing"]:
        lines += ["", "Still missing:"] + [f"- {gap}" for gap in draft["missing"]]
    lines += ["", f"Next steps (runbook: {result['runbook']}):"] + [f"- {step}" for step in draft["next_steps"]]
    lines += ["", f"The AI's own confidence: {draft['confidence']}. That's a word it chose, not a measurement."]
    return restore(alert, "\n".join(lines))


def decide(alert: dict, result: dict, form: dict) -> dict:
    """Only a clear yes with a name lets the page into the case. Everything else is a no."""
    decision, reviewer = form.get("decision"), str(form.get("reviewer", "")).lower()
    reason = str(form.get("reason") or "").strip()
    if not decision:
        return {"event": "expired", "reviewer": None, "reason": "nobody decided in time", "note": None}
    if reviewer not in BOUNDARY["reviewers"]:
        return {"event": "rejected", "reviewer": None, "reason": "the name isn't on the list of reviewers", "note": None}
    if leaks(reason):
        reason = "(removed: there was protected data in it)"
    reason = reason[:300]    # the book has a small box for it
    if decision != "accept":
        return {"event": "rejected", "reviewer": reviewer, "reason": reason or "no reason given", "note": None}
    note = "\n".join([
        f"AI draft, read and accepted by {reviewer.capitalize()}.", "", sheet(alert, result), "",
        "This is a draft, not a verdict. Nothing has been decided or blocked.",
    ])
    return {"event": "approved", "reviewer": reviewer, "reason": reason, "note": note}

# opa test: run it with tools/policy.sh, which also lends us the ten drills from Lab 48
package lindqvist.response_test

import data.lindqvist.response

good := {"action": "block", "address": "203.0.113.45", "case": 93, "approved_by": "maja", "requested_by": "tomas"}

test_every_drill_ends_as_planned if {
	every drill in data.drills {
		question := object.union(drill.request, {"action": drill.do})
		answer := response.allow with input as question
		answer == (drill.expect != "refused")
	}
}

test_an_empty_question_gets_a_no if {
	not response.allow with input as {}
}

test_without_the_short_list_nobody_gets_through if {
	not response.allow with input as good with data.approvers as []
}

# One field missing, and it's over
test_every_field_counts if {
	every field in object.keys(good) {
		not response.allow with input as object.remove(good, [field])
	}
}

test_a_whole_network_never_fits if {
	not response.allow with input as object.union(good, {"address": "203.0.113.0/25"})
}

test_a_no_always_has_a_reason if {
	reasons := response.reasons with input as object.union(good, {"approved_by": "tomas"})
	reasons == {"nobody from the short list has approved it", "the person who approves can't be the one who asks"}
	yes := response.reasons with input as good
	count(yes) == 0
}

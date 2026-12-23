# Who may block an address, or take it off the list again? Rules 1 to 5 of docs/responders/lab-blocklist.md.
package lindqvist.response

# Without a good reason, the answer is no
default allow := false

allow if {
	known_action
	practice_address
	has_case
	approved
	asked
	four_eyes
}

known_action if input.action in {"block", "unblock"}

practice_address if {
	net.cidr_contains("203.0.113.0/24", input.address)
	not contains(input.address, "/")
}

has_case if is_number(input.case)

# The short list lives in policies/people.json
approved if input.approved_by in data.approvers

asked if input.requested_by != ""

four_eyes if input.approved_by != input.requested_by

# The reasons are for people. They don't decide anything.
reasons contains "we don't know this action" if not known_action

reasons contains "only single addresses from 203.0.113.0/24 are allowed here" if not practice_address

reasons contains "there's no case number" if not has_case

reasons contains "nobody from the short list has approved it" if not approved

reasons contains "nobody has asked for it" if not asked

reasons contains "the person who approves can't be the one who asks" if not four_eyes

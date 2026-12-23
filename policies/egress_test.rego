package lindqvist.egress_test

import data.lindqvist.egress

rooms := {"soc": {"internal": true}, "front": {}}

house(name, one) := {"services": {name: one}, "networks": rooms}

test_a_desk_in_a_closed_room_is_fine if {
	egress.deny == set() with input as house("n8n", {"networks": {"soc": null}})
}

test_a_desk_in_an_open_room_is_noticed if {
	egress.deny == {"n8n stands in front, and that room has a door to the street"}
		with input as house("n8n", {"networks": {"soc": null, "front": null}})
}

test_the_hatch_may_do_that if {
	egress.deny == set() with input as house("hatch", {"networks": {"soc": null, "front": null}, "ports": [{}]})
}

test_a_desk_without_a_room_is_noticed if {
	egress.deny == {"n8n has no room, so it would get an open one"} with input as house("n8n", {})
}

test_a_secret_door_is_noticed if {
	egress.deny == {"n8n has made a door of its own"}
		with input as house("n8n", {"networks": {"soc": null}, "ports": [{}]})
}

test_a_name_without_a_reason_is_noticed if {
	egress.deny == {"n8n may leave, but nobody knows why"} with input as house("hatch", {"networks": {"soc": null}})
		with data.egress.may_leave as {"n8n": ""}
}

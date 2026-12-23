# Who may stand in a room with a door to the street? Nobody, except the names in egress.json.
package lindqvist.egress

deny contains message if {
	some name, service in input.services
	some room, _ in service.networks
	not input.networks[room].internal
	not data.egress.may_leave[name]
	message := sprintf("%s stands in %s, and that room has a door to the street", [name, room])
}

# Without a network of its own, Compose would put a service into an open room
deny contains message if {
	some name, service in input.services
	not service.networks
	message := sprintf("%s has no room, so it would get an open one", [name])
}

# A door to this computer belongs to the hatch, and to nobody else
deny contains message if {
	some name, service in input.services
	count(service.ports) > 0
	name != "hatch"
	message := sprintf("%s has made a door of its own", [name])
}

# Whoever is on the list needs a reason
deny contains message if {
	some name, reason in data.egress.may_leave
	reason == ""
	message := sprintf("%s may leave, but nobody knows why", [name])
}

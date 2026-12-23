# Lab 83, Stretch: TheHive moves behind the porter (on paper)

On a branch of its own:

```bash
git switch -c thehive-door
```

## The rule sheet

Below the block for n8n in `compose/caddy/Caddyfile`:

```text
thehive.localhost {
	tls internal
	reverse_proxy thehive:9000
}
```

TheHive only shows meter readings if somebody switches them on, and then at a different address. So there's no
line for them yet. If you ever switch them on, they get one.

## The plan

`test_every_name_of_the_porter_is_on_the_plan` is red until the row in `docs/front-door.md` names the new address:

```markdown
| TheHive | people with a browser | `https://thehive.localhost` | yes |
| TheHive, the back door | our own tools on this computer | `http://localhost:9000` | no, `127.0.0.1` only |
```

Why two rows? `compose.yaml` still publishes port 9000, and our tools use it. `test_every_door_is_on_the_plan` insists
on that.

## The look at the rules

```bash
porter adapt 2>/dev/null | jq -c '.apps.http.servers.srv0.routes[] | {name: .match[0].host,
  rules: [.handle[0].routes[].handle[0].handler]}'
```

```text
{"name":["thehive.localhost"],"rules":["reverse_proxy"]}
{"name":["n8n.localhost"],"rules":["static_response","reverse_proxy"]}
```

(Caddy puts the longer name first.)

## Leave it there

```bash
git add -A && git commit -m "Idea: TheHive behind the porter"
git switch main
```

The branch stays as an idea. Before it becomes real, somebody has to check whether TheHive knows its new address, for
example in the links it sends out.

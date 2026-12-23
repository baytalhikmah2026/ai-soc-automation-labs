# Lab 94, Stretch: which gap does `isolated` close?

Two practice rooms, and a small web server that stands directly on the computer, not in any room:

```bash
docker network create --internal lq-try-1
docker network create --internal -o com.docker.network.bridge.gateway_mode_ipv4=isolated lq-try-2
docker run -d --rm --name lq-try-web --network host python:3.14.11-slim python -m http.server 8765
```

Neither of them has a way to the outside. `/proc/net/route` shows only the neighbours, and no line with `00000000` in the
column `Destination`:

```bash
for room in lq-try-1 lq-try-2; do
  docker run --rm --network $room ubuntu:24.04 cat /proc/net/route
  docker network inspect $room --format '{{json .IPAM.Config}}'
done
```

```text
[{"Subnet":"172.29.0.0/16","Gateway":"172.29.0.1"}]
[{"Subnet":"172.30.0.0/16"}]
```

(That's only the last line of each.) There's the difference: the first room has a `Gateway`, the second one doesn't. And
that gateway is the computer itself. Knock on it, with the address from *your* first line:

```bash
docker run --rm --network lq-try-1 python:3.14.11-slim \
  python -c "import urllib.request; print(urllib.request.urlopen('http://172.29.0.1:8765', timeout=3).status)"
```

```text
200
```

So from an "internal" room, somebody reaches every program that listens on your computer. In the second room, there's no
address that you could knock on at all.

```bash
docker stop lq-try-web
docker network rm lq-try-1 lq-try-2
```

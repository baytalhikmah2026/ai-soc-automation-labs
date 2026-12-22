#!/usr/bin/env bash
# Checks the SOC toolkit: is every tool here, and is it new enough?
# Run it from the project folder: bash tools/check-toolkit.sh

problems=0

# check NAME MINIMUM COMMAND...   runs the command and reads the first version number it prints
check() {
  name=$1; minimum=$2; shift 2
  found=$("$@" 2>/dev/null | grep -oE '[0-9]+(\.[0-9]+)+' | head -n 1)
  if [ -z "$found" ]; then
    echo "MISSING  $name (need $minimum or newer)"
    problems=$((problems + 1))
  elif [ "$(printf '%s\n%s\n' "$minimum" "$found" | sort -V | head -n 1)" != "$minimum" ]; then
    echo "OLD      $name $found (need $minimum or newer)"
    problems=$((problems + 1))
  else
    echo "ok       $name $found"
  fi
}

echo "== Everyday tools =="
check git     2.28 git --version
check curl    7.68 curl --version
check jq      1.6  jq --version
check yq      4.40 yq --version
check make    3.81 make --version
check openssl 1.1  openssl version

echo "== Python =="
check uv      0.14 uv --version
check python  3.14 uv run python --version

# at_least NAME MINIMUM NUMBER [UNIT]   compares a plain number with a minimum
at_least() {
  if [ "${3:-0}" -ge "$2" ] 2>/dev/null; then
    echo "ok       $1 $3 $4"
  else
    echo "TOO LOW  $1 ${3:-unknown} $4 (need $2 or more)"
    problems=$((problems + 1))
  fi
}

echo "== Docker =="
check docker  29.0 docker version --format '{{.Server.Version}}'
check compose 5.0  docker compose version
memory=$(docker info --format '{{.MemTotal}}' 2>/dev/null)
at_least "docker memory" 11 "$((${memory:-0} / 1024 / 1024 / 1024))" GB
at_least "memory map limit" 262144 "$(docker run --rm ubuntu:24.04 cat /proc/sys/vm/max_map_count 2>/dev/null)"

echo
if [ "$problems" -eq 0 ]; then
  echo "Toolkit ready."
else
  echo "$problems problem(s) to fix."
  exit 1
fi

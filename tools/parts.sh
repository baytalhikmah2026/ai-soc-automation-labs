#!/usr/bin/env bash
# What's inside our own images, and in the project itself? One list of ingredients for each of them.
# Usage: bash tools/parts.sh        full lists (CycloneDX) in tmp/parts/, short ones for Git in reports/parts/
set -u

SYFT=anchore/syft:v1.58.0
IMAGES=(lindqvist-checker:1.0 lindqvist-endpoint:4.14.11)
mkdir -p tmp/parts reports/parts

syft() { docker run --rm -e SYFT_CHECK_FOR_APP_UPDATE=false -v "$PWD:/src:ro" "$SYFT" "$@" -q -o cyclonedx-json@1.6; }

short() {    # the full list has a new date and number each time; this one only changes if an ingredient does
  jq -r '.components[] | select(.type != "file") | "\(.type)  \(.name)  \(.version // "-")"' "tmp/parts/$1.json" \
    | LC_ALL=C sort -u > "tmp/parts/$1.txt"
  [ -s "tmp/parts/$1.txt" ] || { echo "$1: the list is empty, so something went wrong"; return 1; }
  cp "tmp/parts/$1.txt" "reports/parts/$1.txt"
  echo "$1: $(wc -l < "reports/parts/$1.txt") ingredients"
}

image() {    # syft gets the packed image as a file, and never the keys to Docker itself
  local name=${1%%:*}
  docker save "$1" -o "tmp/parts/$name.tar" \
    && syft "docker-archive:/src/tmp/parts/$name.tar" > "tmp/parts/$name.json" && short "$name"
  local result=$?
  rm -f "tmp/parts/$name.tar"
  return $result
}

project() { syft dir:/src --exclude './.venv/**' --exclude './tmp/**' > tmp/parts/project.json && short project; }

jobs=()
for each in "${IMAGES[@]}"; do image "$each" & jobs+=($!); done
project & jobs+=($!)
wrong=0
for job in "${jobs[@]}"; do wait "$job" || wrong=1; done
exit $wrong

#!/usr/bin/env bash
# Makes the certificate for MISP's glass door, once. It is valid for two years.
set -euo pipefail

DIR=compose/misp/private
if [ -e "$DIR/cert.pem" ]; then echo "already there: $DIR/cert.pem"; exit 0; fi

mkdir -p "$DIR"
# The names under which the door may be called: from your browser, and from the other containers
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 730 \
  -subj '/CN=Lindqvist MISP' \
  -addext 'subjectAltName=DNS:localhost,DNS:misp,IP:127.0.0.1' \
  -keyout "$DIR/key.pem" -out "$DIR/cert.pem"

# nginx reads both files under a user number of its own
chmod 644 "$DIR/key.pem" "$DIR/cert.pem"
echo "written: $DIR/cert.pem"

#!/usr/bin/env bash
# Brings your private .env up to date with .env.example.
# It adds what is missing and never changes a value you already have.
set -eu

touch .env
chmod 600 .env

while IFS= read -r line; do
  # Skip empty lines and comments
  case "$line" in ''|'#'*) continue ;; esac

  name=${line%%=*}
  value=${line#*=}

  # Already in .env? Then leave it alone
  if grep -q "^$name=" .env; then continue; fi

  case "$value" in
    generate-password) value="Lq1-$(openssl rand -hex 16)" ;;
    generate-key)      value=$(openssl rand -hex 32) ;;
    generate-key40)    value=$(openssl rand -hex 20) ;;   # MISP wants exactly 40 characters
    ask-docker)        value=$(docker run --rm -v /var/run/docker.sock:/s ubuntu:24.04 stat -c %g /s) ;;
  esac

  echo "$name=$value" >> .env
  echo "added $name"
done < .env.example

echo "Your .env is up to date."

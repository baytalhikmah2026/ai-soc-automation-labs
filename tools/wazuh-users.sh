#!/usr/bin/env bash
# Writes the user list of the Wazuh indexer. It holds hashes, never the passwords themselves.
set -eu

out=compose/wazuh/private/internal_users.yml
hasher=/usr/share/wazuh-indexer/plugins/opensearch-security/tools/hash.sh

setting() { grep "^$1=" .env | cut -d= -f2-; }

make_hash() {
  PASSWORD=$(setting "$1") docker run --rm -e PASSWORD -e OPENSEARCH_JAVA_HOME=/usr/share/wazuh-indexer/jdk \
    --entrypoint bash "wazuh/wazuh-indexer:$(setting WAZUH_VERSION)" "$hasher" -env PASSWORD | tail -n 1
}

mkdir -p compose/wazuh/private
cat > "$out" <<USERS
_meta:
  type: "internalusers"
  config_version: 2

# For people and for the manager
admin:
  hash: "$(make_hash WAZUH_INDEXER_PASSWORD)"
  reserved: true
  backend_roles: ["admin"]

# For the dashboard
kibanaserver:
  hash: "$(make_hash WAZUH_DASHBOARD_PASSWORD)"
  reserved: true
USERS
echo "written: $out"

setting WAZUH_ENROLL_PASSWORD > compose/wazuh/private/authd.pass
echo "written: compose/wazuh/private/authd.pass"

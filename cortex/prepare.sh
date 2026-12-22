#!/bin/bash
# Runs once before the laboratory opens: the folder for the jobs, and a login for the card index.
set -euo pipefail

chown 1001:1001 /tmp/cortex-jobs

# The passwords go to curl through a file, never through the command line.
# Right after its start, Elasticsearch may not know them yet. Then curl simply asks again
as_elastic() {
  curl -sS --fail-with-body --retry 20 --retry-delay 3 --retry-all-errors -o /dev/null -K <(printf 'user = "elastic:%s"' "$ELASTIC_PASSWORD") \
    -H 'Content-Type: application/json' "$@"
}

# Cortex may only touch its own drawers
as_elastic -X PUT http://elasticsearch:9200/_security/role/cortex_role -d '{
  "cluster": ["monitor"],
  "indices": [{"names": ["cortex", "cortex_*"], "privileges": ["create_index", "read", "write", "view_index_metadata"]}]
}'
printf '{"password": "%s", "roles": ["cortex_role"]}' "$CORTEX_ES_PASSWORD" |
  as_elastic -X PUT http://elasticsearch:9200/_security/user/cortex -d @-
echo "The laboratory may open."

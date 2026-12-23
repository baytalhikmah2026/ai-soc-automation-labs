# Stretch solution, Lab 81: a window of his own for Tomas

1. A password for him, at the end of `.env.example`, then `bash tools/sync-env.sh`:

   ```text
   WAZUH_TOMAS_PASSWORD=generate-password
   ```

2. In `tools/wazuh-users.sh`, one more person behind `kibanaserver`, before the line `USERS`:

   ```bash

   # Tomas looks, and changes nothing
   tomas:
     hash: "$(make_hash WAZUH_TOMAS_PASSWORD)"
     reserved: false
     backend_roles: ["readall"]
   ```

3. In `policies/people.json`, at the desk `Wazuh`:

   ```json
   "tomas": ["tomas", "readall"],
   ```

   Then renew the table: `uv run python tools/rights.py --table`, and put it into `docs/rbac-matrix.md`.

4. Hand the new list to the memory of the detective, and compare:

   ```bash
   bash tools/wazuh-users.sh
   docker compose --profile wazuh up -d --wait
   docker compose exec -T wazuh.indexer bash -c 'export OPENSEARCH_JAVA_HOME=/usr/share/wazuh-indexer/jdk
     cd /usr/share/wazuh-indexer && bash plugins/opensearch-security/tools/securityadmin.sh -t internalusers \
     -f config/opensearch-security/internal_users.yml -icl -nhnv -h wazuh.indexer \
     -cacert config/certs/root-ca.pem -cert config/certs/admin.pem -key config/certs/admin-key.pem' | tail -3
   make rights
   ```

`readall` comes with the product: read every index, write none. That's the first half of Tomas's right, the half for the
alerts. The second half, for the pages about the agents and the rules, lives in the manager: in the dashboard under
**Server management > Security**, where the user gets linked to the role `readonly`. Until that's done, those pages stay
empty for him, and that's the right direction for a gap.

In Lab 82, this password needs a row of its own on the page about the secrets.

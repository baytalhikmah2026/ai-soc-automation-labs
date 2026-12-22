# Lab 32 Stretch Challenge: solution

Goal: an account for the auditor's week that can only read, and that stops working afterwards.

```bash
setting() { grep "^$1=" .env | cut -d= -f2-; }
URL=http://localhost:9000/api/v1
PASSWORD=Lq1-for-the-audit-week

# Create the account
curl -s -u "admin@thehive.local:$(setting THEHIVE_ADMIN_PASSWORD)" \
  -H 'X-Organisation: admin' -H 'Content-Type: application/json' "$URL/user" \
  -d "{\"login\":\"auditor@lindqvist.test\",\"name\":\"DORA auditor\",\"profile\":\"read-only\",
       \"type\":\"Normal\",\"organisation\":\"lindqvist\",\"password\":\"$PASSWORD\"}" | jq -r .login

# May the auditor open a case?
curl -s -o /dev/null -w '%{http_code}\n' -u "auditor@lindqvist.test:$PASSWORD" \
  -H 'Content-Type: application/json' "$URL/case" -d '{"title":"May I?","description":"A question"}'

# The week is over: lock the account
curl -s -X PATCH -u "admin@thehive.local:$(setting THEHIVE_ADMIN_PASSWORD)" \
  -H 'X-Organisation: admin' -H 'Content-Type: application/json' \
  "$URL/user/auditor@lindqvist.test" -d '{"locked": true}'

# Does the badge still work?
curl -s -o /dev/null -w '%{http_code}\n' -u "auditor@lindqvist.test:$PASSWORD" "$URL/user/current"
```

```text
auditor@lindqvist.test
403
401
```

403 says: "I know you, but you may not do that." 401 says: "I don't know you (any more)." The account is locked and
not deleted, so the name of the auditor stays readable wherever it appears.

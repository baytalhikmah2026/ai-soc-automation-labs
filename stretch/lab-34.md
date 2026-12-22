# Lab 34 Stretch Challenge: solution

Goal: a field that accepts whole numbers only.

Add this as the fourth entry in `thehive/custom-fields.json` (and a comma after the third one):

```json
  {
    "name": "members-affected",
    "displayName": "Members affected",
    "group": "governance",
    "description": "How many members are touched? An honest estimate is better than an empty field.",
    "type": "integer",
    "mandatory": false,
    "options": []
  }
```

```bash
bash tools/hive-fields.sh

setting() { grep "^$1=" .env | cut -d= -f2-; }
hive() { curl -s -u "tomas@lindqvist.test:$(setting THEHIVE_TOMAS_PASSWORD)" -H 'Content-Type: application/json' "$@"; }

hive http://localhost:9000/api/v1/case \
  -d '{"title":"Practice","description":"How many?","customFields":{"members-affected":"many"}}' | jq -r .message

CASE=$(hive http://localhost:9000/api/v1/case \
  -d '{"title":"Practice","description":"How many?","customFields":{"members-affected":12}}' | jq -r .number)
hive -X DELETE "http://localhost:9000/api/v1/case/$CASE" -w '%{http_code}\n'
```

```text
Invalid value type for custom field.
  Expected: integer
  Found   : "many" (class play.api.libs.json.JsString)

204
```

The number 12 went in without a word. If you'd like to see the new box on the form, add it to the template's
`customFields` as well.

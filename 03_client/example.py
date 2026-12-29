import json

body = '[{"id": 7, "status": "open"}]'
print(json.loads(body)[0]["id"])

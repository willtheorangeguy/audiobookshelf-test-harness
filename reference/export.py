import json, os, urllib.request as http
from pathlib import Path

info = json.load(open("/client/input.json"))
item = info["expected"]["item"]
req = http.Request(
    os.environ["SERVER_URL"] + "/api/me/progress/" + item,
    headers={"Authorization": "Bearer " + info["token"]},
)
data = json.load(http.urlopen(req, timeout=10))
Path("/client/result.json").write_text(
    json.dumps(dict(item=data["libraryItemId"], position=data["currentTime"]))
)

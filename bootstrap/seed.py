import json, os, time, urllib.request as http, urllib.parse as url
from pathlib import Path

root = os.environ["SERVER_URL"]
client = Path("/client")
headers = {}


def call(path, data=None, method=None):
    req = http.Request(
        root + path,
        None if data is None else json.dumps(data).encode(),
        {"Content-Type": "application/json", **headers},
        method=method,
    )
    with http.urlopen(req, timeout=10) as response:
        b = response.read()
        return json.loads(b) if b.startswith((b"{", b"[")) else b


def wait(label, fn, seconds=180):
    deadline = time.monotonic() + seconds
    error = "empty"
    while time.monotonic() < deadline:
        try:
            value = fn()
            if value:
                return value
        except Exception as e:
            error = type(e).__name__ + str(getattr(e, "code", ""))
        time.sleep(2)
    raise SystemExit(label + " failed " + error)


def save(expected, token=""):
    (client / "input.json").write_text(json.dumps(dict(expected=expected, token=token)))


secret = Path("/secret").read_text()
admin = dict(username="root", password=secret)
status = wait("bootstrap", lambda: call("/status"))
(client / "version").write_text(
    status.get("serverVersion", status.get("version", "unknown"))
)
if not status["isInit"]:
    call("/init", dict(newRoot=admin))


def login(user):
    res = call("/login", user)["user"]
    token = res.get("accessToken") or res["token"]
    headers["Authorization"] = "Bearer " + token
    return token


login(admin)
libs = "/api/libraries"
library = next(iter(call(libs)["libraries"]), None) or call(
    libs, dict(name="Books", mediaType="book", folders=[dict(fullPath="/media")])
)
base = libs + "/" + library["id"]
user = dict(
    username="reader",
    password=__import__("hashlib")
    .sha256(("reader" + secret).encode())
    .hexdigest()[:28],
)
if not any(u["username"] == "reader" for u in call("/api/users")["users"]):
    call(
        "/api/users",
        dict(
            **user,
            type="user",
            isActive=True,
            permissions=dict(download=False, update=False, accessAllLibraries=True),
        ),
    )
call(base + "/scan", {})
token = login(user)


def fixture():
    for row in call(base + "/items")["results"]:
        book = call("/api/items/" + row["id"] + "?expanded=1")["media"]
        if book["metadata"]["title"] == "Quiet Shore" and [
            c["title"] for c in book["chapters"]
        ] == ["Arrival", "Departure"]:
            return row["id"]


item = wait("missing chaptered book", fixture, 300)
path = "/api/me/progress/" + item
call(path, dict(currentTime=3, duration=12, progress=0.25, isFinished=False), "PATCH")
assert call(path)["currentTime"] == 3
save(dict(item=item, position=3), token)

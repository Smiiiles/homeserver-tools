#!/usr/bin/env python3
import http.cookiejar, json, subprocess, sys, urllib.parse, urllib.request

HOME = "http://192.168.1.10:8090"
KEYS = ["excluded_file_names_enabled", "excluded_file_names", "add_trackers_from_url_enabled", "add_trackers_url", "add_trackers_enabled", "add_trackers"]

def env(path):
    out = {}
    for l in open(path):
        if "=" in l and not l.startswith("#"):
            k, v = l.strip().split("=", 1)
            out[k] = v.strip("'\"")
    return out

e = env("/etc/homeserver-tools/qbit.env")
jar = http.cookiejar.CookieJar()
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
op.addheaders = [("Referer", HOME)]
op.open(HOME + "/api/v2/auth/login", urllib.parse.urlencode({"username": e["QB_USER"], "password": e.get("HOME_QB_PASS", e["QB_PASS"])}).encode(), timeout=20)
prefs = json.load(op.open(HOME + "/api/v2/app/preferences", timeout=20))
new = {k: prefs[k] for k in KEYS if k in prefs}
if "--password" in sys.argv:
    new["web_ui_password"] = e["QB_PASS"]
data = urllib.parse.urlencode({"json": json.dumps(new)})
subprocess.run(["docker", "exec", "qbittorrent", "curl", "-fsS", "--data", data, "http://localhost:8080/api/v2/app/setPreferences"], check=True)
print("copied from the main server:", ", ".join(k for k in new if k != "web_ui_password"), "| password set" if "--password" in sys.argv else "")

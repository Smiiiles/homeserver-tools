#!/usr/bin/env python3
import json, os, sys, time, smtplib, urllib.request, urllib.parse, http.cookiejar
from email.message import EmailMessage

URL = "http://localhost:8090"
WANT = "https://raw.githubusercontent.com/ngosang/trackerslist/master/trackers_best.txt"
LOG = "/var/log/qbit-trackers-guard.log"
QB_ENV = "/etc/homeserver-tools/qbit.env"
SMTP_ENV = "/etc/homeserver-tools/smtp.env"
STATE = "/var/lib/qbit-trackers-guard/state.json"

def log(msg):
    with open(LOG, "a") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")

def load_env(path):
    env = {}
    for line in open(path):
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip("\"'")
    return env

def mail(subject, body):
    try:
        c = load_env(SMTP_ENV)
        def pick(*names):
            for k, v in c.items():
                if any(k.upper() == n or k.upper().endswith("_" + n) for n in names):
                    return v
            return None
        host = pick("HOST", "SERVER") or "smtp.gmail.com"
        port = int(pick("PORT") or 465)
        user = pick("USER", "USERNAME", "LOGIN")
        pw = pick("PASS", "PASSWORD")
        to = pick("TO") or "you@example.com"
        frm = pick("FROM") or user
        m = EmailMessage()
        m["Subject"], m["From"], m["To"] = subject, frm, to
        m.set_content(body)
        if port == 465:
            s = smtplib.SMTP_SSL(host, port, timeout=30)
        else:
            s = smtplib.SMTP(host, port, timeout=30)
            s.starttls()
        s.login(user, pw)
        s.send_message(m)
        s.quit()
        log("mail sent: " + subject)
    except Exception as e:
        log(f"mail failed: {e}")

def load_state():
    try:
        return json.load(open(STATE))
    except Exception:
        return {}

def save_state(s):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(s, open(STATE, "w"))

def fail(kind, msg):
    log("ERROR " + msg)
    print("ERROR " + msg)
    s = load_state()
    if s.get("error") != kind:
        mail("qbit-trackers-guard: ERROR " + kind, f"qbit-trackers-guard on LaptopServer failed:\n\n{msg}\n\nLog: {LOG}")
        s["error"] = kind
        save_state(s)
    sys.exit(1)

def clear_error():
    s = load_state()
    if s.get("error"):
        mail("qbit-trackers-guard: recovered", f"qbit-trackers-guard on LaptopServer is working again (previous error: {s['error']}).")
        s["error"] = None
        save_state(s)

if "--test-mail" in sys.argv:
    mail("qbit-trackers-guard test", "Test mail from qbit-trackers-guard on LaptopServer.")
    print("sent, check " + LOG)
    sys.exit(0)

env = load_env(QB_ENV)
cj = http.cookiejar.CookieJar()
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
op.addheaders = [("Referer", URL)]

def post(path, data):
    return op.open(URL + path, urllib.parse.urlencode(data).encode(), timeout=30)

def prefs():
    return json.load(op.open(URL + "/api/v2/app/preferences", timeout=30))

try:
    post("/api/v2/auth/login", {"username": env["QB_USER"], "password": env["QB_PASS"]})
    p = prefs()
except Exception as e:
    fail("api", f"api: {e}")

if "add_trackers_from_url_enabled" not in p or "add_trackers_url" not in p:
    fail("keys", "preference keys not found, nothing changed")

if p["add_trackers_from_url_enabled"] and p["add_trackers_url"] == WANT:
    clear_error()
    print("OK")
    sys.exit(0)

old = f"enabled={p['add_trackers_from_url_enabled']} url={p['add_trackers_url']!r}"
log("FIX " + old)
try:
    post("/api/v2/app/setPreferences", {"json": json.dumps({"add_trackers_from_url_enabled": True, "add_trackers_url": WANT})})
    p = prefs()
except Exception as e:
    fail("api", f"api during fix: {e}")

if not (p["add_trackers_from_url_enabled"] and p["add_trackers_url"] == WANT):
    fail("verify", f"fix did not stick, now enabled={p['add_trackers_from_url_enabled']} url={p['add_trackers_url']!r}")

clear_error()
mail("qbit-trackers-guard: trackers_best re-enabled", f"qBittorrent's auto-append trackers setting was off or changed ({old}).\n\nSet back to {WANT}.")
print("FIXED")

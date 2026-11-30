#!/usr/bin/env python3
import getpass, os, time
from uptime_kuma_api import UptimeKumaApi, MonitorType, NotificationType

LOCAL = "http://127.0.0.1:3002"
HOME_KUMA = "http://192.168.1.10:3002"
SELF_TS = "http://100.64.0.2:3002"
SMTP_ENV = "/etc/homeserver-tools/smtp.env"
OK = ["200-299", "300-399", "401"]

def smtp():
    e = {}
    for l in open(SMTP_ENV):
        if "=" in l and not l.lstrip().startswith("#"):
            k, v = l.strip().split("=", 1)
            e[k.replace("export ", "").strip().upper()] = v.strip().strip("'\"")
    pick = lambda *ks, d=None: next((e[k] for k in ks if k in e), d)
    user = pick("SMTP_USER", "SMTP_USERNAME", "GMAIL_USER", "MAIL_USER", "USER")
    port = int(pick("SMTP_PORT", "PORT", d="587"))
    return dict(smtpHost=pick("SMTP_HOST", "SMTP_SERVER", "HOST", d="smtp.gmail.com"), smtpPort=port, smtpSecure=port == 465,
                smtpUsername=user, smtpPassword=pick("SMTP_PASS", "SMTP_PASSWORD", "GMAIL_APP_PASSWORD", "PASSWORD", "PASS"),
                smtpFrom=pick("SMTP_FROM", "MAIL_FROM", d=user), smtpTo=pick("MAIL_TO", "SMTP_TO", "TO"))

def defaults(api):
    return {n["id"]: True for n in api.get_notifications() if n.get("isDefault")}

def ensure(api, have, notif, name, **kw):
    if name in have:
        print("exists:", name)
        return None
    kw.setdefault("interval", 60)
    kw.setdefault("maxretries", 2)
    r = api.add_monitor(name=name, notificationIDList=notif, **kw)
    print("added:", name)
    return r

lu = input("This server's Uptime Kuma username: ")
pw = getpass.getpass("This server's Uptime Kuma password: ")
with UptimeKumaApi(LOCAL, timeout=30) as api:
    time.sleep(3)
    api.login(lu, pw)
    if not any(n["name"] == "Email" for n in api.get_notifications()):
        api.add_notification(name="Email", type=NotificationType.SMTP, isDefault=True, applyExisting=True, **smtp())
        print("added: Email notification")
    notif = defaults(api)
    have = {m["name"] for m in api.get_monitors()}
    H = MonitorType.HTTP
    ensure(api, have, notif, "qBittorrent", type=H, url="http://127.0.0.1:8090", accepted_statuscodes=OK)
    ensure(api, have, notif, "Prowlarr", type=H, url="http://127.0.0.1:9696/ping", accepted_statuscodes=OK)
    ensure(api, have, notif, "cross-seed", type=H, url="http://127.0.0.1:2468/api/ping", accepted_statuscodes=OK)
    ensure(api, have, notif, "Cleanuparr", type=H, url="http://127.0.0.1:11011", accepted_statuscodes=OK)
    ensure(api, have, notif, "Pi-hole", type=MonitorType.DNS, hostname="example.com", dns_resolve_server="127.0.0.1", port=53)
    ensure(api, have, notif, "Unbound", type=MonitorType.DNS, hostname="example.com", dns_resolve_server="172.30.53.3", port=53)
    ensure(api, have, notif, "Scrutiny", type=H, url="http://127.0.0.1:8088/api/health", accepted_statuscodes=OK)
    ensure(api, have, notif, "Dashdot", type=H, url="http://127.0.0.1:3003", accepted_statuscodes=OK)
    ensure(api, have, notif, "Homarr", type=H, url="http://127.0.0.1:7575", accepted_statuscodes=OK)
    ensure(api, have, notif, "Portainer Agent", type=MonitorType.PORT, hostname="127.0.0.1", port=9001)
    ensure(api, have, notif, "Main server Uptime Kuma", type=H, url=HOME_KUMA, accepted_statuscodes=OK, maxretries=4)
    r = ensure(api, have, notif, "Server disks", type=MonitorType.PUSH, interval=600)
    if r:
        token = api.get_monitor(r["monitorID"])["pushToken"]
        with open("/etc/disk-alert.url", "w") as f:
            f.write(f"{LOCAL}/api/push/{token}?status=up&msg=OK&ping=\n")
        os.chmod("/etc/disk-alert.url", 0o600)
        print("wrote /etc/disk-alert.url")

hu = input("Main server Uptime Kuma username: ")
hp = getpass.getpass("Main server Uptime Kuma password: ")
with UptimeKumaApi(HOME_KUMA, timeout=30) as api:
    time.sleep(3)
    api.login(hu, hp)
    have = {m["name"] for m in api.get_monitors()}
    ensure(api, have, defaults(api), "Second server Uptime Kuma", type=MonitorType.HTTP, url=SELF_TS, accepted_statuscodes=OK, maxretries=4)

import subprocess
import json
import shutil
import os
import time

results = []

def report(name, status, detail):
    results.append({
        "check": name,
        "status": status,
        "detail": detail
    })

def run(args, timeout=15):
    try:
        p = subprocess.run(
            args, capture_output=True,
            text=True, timeout=timeout
        )
        return p.returncode, p.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return 255, ""

# Storage thresholds: warning, critical.
storage = {
    "/": (65, 80),
    "/mnt/photos": (80, 90),
    "/mnt/immich-backup": (80, 90)
}

for path, (warning, critical) in storage.items():
    if path != "/" and not os.path.ismount(path):
        report(path, "FAIL", "Drive not mounted")
        continue
    try:
        usage = shutil.disk_usage(path)
        used = round(usage.used * 100 / usage.total)
        status = (
            "FAIL" if used >= critical else
            "WARN" if used >= warning else "PASS"
        )
        report(path, status, f"{used}% used")
    except OSError:
        report(path, "FAIL", "Storage unavailable")

# Individual production containers.
containers = {
    "immich_server": True,
    "immich_machine_learning": True,
    "immich_postgres": True,
    "immich_redis": True,
    "pihole": True,
    "uptime-kuma": True,
    "portainer": False,
    "opengym-api-1": True,
    "opengym-web-1": True
}

for name, requires_health in containers.items():
    rc, output = run([
        "docker", "inspect",
        "--format",
        "{{json .State}}", name
    ])
    if rc != 0:
        report(name, "FAIL", "Container unavailable")
        continue
    try:
        state = json.loads(output)
        running = state.get("Running", False)
        health = state.get("Health", {}).get(
            "Status", "not configured"
        )
        passed = running and (
            not requires_health or health == "healthy"
        )
        report(
            name, "PASS" if passed else "FAIL",
            f"Running={running}; health={health}"
        )
    except (ValueError, TypeError):
        report(name, "FAIL", "Unknown container state")

# Maintenance timers.
timers = [
    "apt-daily.timer",
    "apt-daily-upgrade.timer",
    "immich-weekly-backup.timer",
    "immich-db-replicate.timer",
    "immich-patch-updater.timer"
]

for timer in timers:
    rc, output = run([
        "systemctl", "show", timer,
        "-p", "ActiveState",
        "-p", "UnitFileState",
        "-p", "NextElapseUSecRealtime"
    ])
    props = dict(
        line.split("=", 1)
        for line in output.splitlines()
        if "=" in line
    )
    next_run = props.get("NextElapseUSecRealtime", "")
    passed = (
        rc == 0
        and props.get("ActiveState") == "active"
        and props.get("UnitFileState") == "enabled"
        and next_run not in ("", "n/a", "0")
    )
    report(
        timer, "PASS" if passed else "FAIL",
        next_run or "Next execution unavailable"
    )

# Existing backup safety checker.
rc, output = run([
    "python3",
    "/usr/local/lib/immich-updater/check_backup.py"
], timeout=120)

report(
    "Immich backup safety",
    "PASS" if rc == 0 else "FAIL",
    output or f"Checker exit status: {rc}"
)

# Persistent weekly backup timestamp.
try:
    with open(
        "/var/lib/immich-updater/full-backup-success"
    ) as f:
        stamp = int(f.read().strip())

    age = (time.time() - stamp) / 86400
    report(
        "Weekly backup completion",
        "PASS" if 0 <= age <= 10 else "FAIL",
        f"{age:.1f} days old"
    )
except (OSError, ValueError):
    report(
        "Weekly backup completion",
        "FAIL", "Completion record unavailable"
    )

# Failed systemd services.
rc, output = run([
    "systemctl", "--failed",
    "--plain", "--no-legend", "--no-pager"
])

report(
    "Systemd",
    "FAIL" if rc != 0 else
    "WARN" if output else "PASS",
    output or (
        "No failed services" if rc == 0
        else "Unable to determine service status"
    )
)

# Tailscale backend connection.
rc, output = run(["tailscale", "status", "--json"])
try:
    state = json.loads(output) if rc == 0 else {}
    connected = (
        state.get("BackendState") == "Running"
        and bool(state.get("TailscaleIPs"))
    )
except ValueError:
    connected = False

report(
    "Tailscale",
    "PASS" if connected else "FAIL",
    "Backend running" if connected
    else "Connection not verified"
)

# Pending reboot.
reboot = os.path.exists("/var/run/reboot-required")
report(
    "Reboot",
    "WARN" if reboot else "PASS",
    "Required" if reboot else "Not required"
)

# Maintenance notification delivery evidence.
jobs = {
    "immich-weekly-backup": 8,
    "immich-db-replicate": 26 / 24,
    "immich-patch-updater": 8
}

for job, max_days in jobs.items():
    since = f"{int(max_days * 24)} hours ago"

    rc, output = run([
        "journalctl",
        "-u", f"homelab-maintenance-notify@up-{job}.service",
        "--since", since,
        "--no-pager", "-o", "cat"
    ])

    passed = rc == 0 and (
        f"PASS: {job}.service notification up" in output
    )

    report(
        f"Notification: {job}",
        "PASS" if passed else "WARN",
        "Recent successful heartbeat delivery"
        if passed else "Recent delivery not verified"
    )

# External checks require separate verification.

import sqlite3

expected_monitors = {
    "Immich",
    "Portainer",
    "Pi-hole DNS",
    "Pi-hole Web",
    "Ubuntu Updates",
    "Immich Weekly Backup",
    "Immich Database Replication",
    "Immich Patch Preparation"
}

try:
    with sqlite3.connect(
        "file:/var/lib/docker/volumes/uptime-kuma/_data/kuma.db?mode=ro",
        uri=True,
        timeout=5
    ) as db:
        db.execute("PRAGMA query_only=ON")

        rows = db.execute("""
            SELECT m.name, m.active, h.status, h.time,
                   m.interval,
                   (julianday('now') - julianday(h.time)) * 86400
            FROM monitor m
            LEFT JOIN heartbeat h ON h.id = (
                SELECT id FROM heartbeat
                WHERE monitor_id = m.id
                ORDER BY id DESC LIMIT 1
            )
            ORDER BY m.name
        """).fetchall()

        found = set()

        for name, active, status, timestamp, interval, age in rows:
            name = name.strip()
            found.add(name)

            if not active:
                level, detail = "WARN", "Paused"
            elif status == 0:
                level, detail = "FAIL", "DOWN"
            elif status == 1:
                if age is None or not interval or age > interval:
                    level, detail = "WARN", "Heartbeat overdue or unverified"
                else:
                    level, detail = "PASS", "UP"
            elif status == 2:
                level, detail = "WARN", "PENDING"
            elif status == 3:
                level, detail = "WARN", "MAINTENANCE"
            else:
                level, detail = "WARN", "UNKNOWN - no verified heartbeat"

            report("Kuma: " + name, level, detail)

        for name in sorted(expected_monitors - found):
            report("Kuma: " + name, "FAIL", "Monitor missing")

except Exception as e:
    report("Uptime Kuma monitors", "WARN",
           "Unable to verify: " + type(e).__name__)


report(
    "Off-LAN remote access",
    "WARN",
    "External connectivity test required"
)

def classify(checks):
    if any(c["status"] == "FAIL" for c in checks):
        return "NOT READY"
    if any(c["status"] != "PASS" for c in checks):
        return "ATTENTION"
    return "READY"

assert classify([{"status": "PASS"}]) == "READY"
assert classify([{"status": "WARN"}]) == "ATTENTION"
assert classify([{"status": "FAIL"}]) == "NOT READY"
assert classify([{"status": "UNKNOWN"}]) == "ATTENTION"

print(json.dumps({
    "readiness": classify(results),
    "checks": results
}))

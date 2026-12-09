# Expanded Ansible Homelab Health-Check V2 — December 7, 2026

**Project #20:** Expanded Ansible travel readiness
**Status:** Completed for the originally defined automated readiness-assessment acceptance scope
**Verification:** December 7, 2026. **Reported readiness: ATTENTION**, not READY.
**Production change boundary:** Original Ansible playbook and original Docker application update checker preserved; V2 is a separate implementation.

## Purpose

The original Ansible health check offers read-only infrastructure observations. V2 expands this into an evidence-sensitive **READY / ATTENTION / NOT READY** assessment rather than assuming a clean Ansible recap proves every service and dependency is ready for travel.

New controller-side files (names only; source has **not** been approved for public publication):

- `homelab-health-check-v2.yml`
- `homelab-readiness.py`

Original files retained:

- `homelab-health-check.yml`
- `docker-update-check.py`

Initial backup copies of the original files were verified using SHA-256. Source-code publication remains [Project #60](../docs/PROJECT-STATUS.md), currently **Planned**; this document is a sanitized architectural account, **not the unpublished source code**.

## Architecture and responsibilities

```text
Mac Ansible controller
  | 
  +-- original homelab-health-check.yml  (preserved)
  +-- original docker-update-check.py   (preserved)
  |
  +-- homelab-health-check-v2.yml       (new, read-only orchestration)
          |
          +-- Ubuntu host: systemd, mounts, storage, CPU/RAM/uptime,
          |   Docker statuses, backup dates, timers, reboot status,
          |   Tailscale and application update metadata
          |
          +-- Uptime Kuma SQLite: read-only monitor inventory /
          |   last maintenance heartbeats / status signals
          |
          +-- homelab-readiness.py      (new, normalization,
                                        evidence classification
                                        and summary)
                  |
                  +-- READY / ATTENTION / NOT READY
```

The Ansible playbook runs inspection tasks; the Python helper turns the observed evidence into readiness reporting. This uses read-only SQLite access to Uptime Kuma monitor records; it **does not modify** the monitoring database.

## Reported assessment coverage

- CPU utilization, uptime and memory.
- Root, primary photo and backup storage capacities and mount presence.
- Latest backup safety/freshness and persistent weekly-backup completion timestamp.
- Individual Docker container running/health conditions.
- Maintenance timer state and failed systemd services.
- Tailscale backend connectivity status.
- Required reboot state.
- Maintenance notification delivery and most recent heartbeats.
- Uptime Kuma monitor inventory, including missing, paused, overdue, UNKNOWN and unhealthy monitors.
- Application-level Docker update detection, using the **existing** checker.

**Interpretation:** READY means all implemented readiness conditions are satisfied by the evidence available to V2; ATTENTION indicates warnings/unresolved conditions; NOT READY is reserved for conditions the implementation classifies as blocking. The handoff establishes these categories but **does not provide the exact numeric thresholds or every branch condition**; do not invent detailed cutoff rules.

## Troubleshooting A — Ansible SSH-agent authentication

- Direct manual SSH succeeded with an existing encrypted **ED25519** key.
- Ansible SSH authentication failed because the local SSH agent had **no loaded identities**.
- Loaded the existing key via `ssh-add`, then Ansible authentication recovered.
- No server SSH policy, firewall, keys or credentials were modified.

This illustrates a distinction between server-side authentication policy and local controller-side agent state.

## Troubleshooting B — Uptime Kuma monitor-name normalization

- Pi-hole DNS itself was operational.
- V2 initially reported its monitor as **missing** because unexpected whitespace prevented exact-name matching.
- Python string normalization corrected the false missing-monitor alert.
- This was a monitor-metadata matching problem, not a DNS outage.

## Final verified run — December 7

```text
Ansible tasks passed: 19
Changed: 0
Unreachable: 0
Failed: 0

Uptime Kuma monitors:
  UP: 7
  DOWN: 0
  UNKNOWN: 1

Overall readiness: ATTENTION
```

A successful **19-task Ansible execution** proves the inspection ran without task failure; it **does not** imply READY. One monitor was UNKNOWN, four Ubuntu phased updates remained deferred, and later maintenance validation was still outstanding.

## December 8, 2026 — Verified V3-compatible integration

The V2 assessment architecture was extended into a **single-play V3-compatible** health-check with existing dashboard information. Initial native Ansible `become` / `-K` escalation passed syntax checks but failed at the first privileged Docker task with a **12-second** sudo-rs prompt timeout. The validated solution retained the previous interactive sudo method and limited credentials to one prompt per run, protected password-bearing tasks using `no_log: true`, and did not enable passwordless sudo or replace sudo-rs.

The production `homelab-health-check-v3-compatible.yml` passed **19 tasks, changed=0 failed=0 unreachable=0** at **21:04 PST**. A 120-minute sudo credential cache was configured and immediately tested, though its complete duration remains untested and it widens the authorization window. The system reported **ATTENTION**, not READY, with 7 UP and 1 UNKNOWN Uptime Kuma monitors and 20 Ubuntu package updates.

See the [dedicated V3 troubleshooting report](ansible-health-check-v3.md). Public code publication is unfinished Project #60.

## Documented limitations

1. **Manual off-LAN client connectivity has not been verified**; Tailscale backend status alone does not prove successful travel access.
2. Controlled testing of *every* READY/ATTENTION/NOT READY classification branch is not established.
3. Four GStreamer Ubuntu phased updates were deferred according to Ubuntu rollout policy.
4. Actual **December 9 scheduled patch execution and corresponding notification** still need checking.
5. Uptime Kuma runs on the same host; total host failure could impair alert delivery.

## Follow-up and links

- [Original read-only Ansible health check](ansible-health-check.md)
- [Docker application update checker](docker-application-update-checker.md)
- [Immich maintenance Push monitors](immich-maintenance-notifications.md)
- [Travel Check Checklist](../docs/travel-check-checklist.md)

**Next non-destructive improvement:** Test off-home-Wi-Fi Tailscale/SSH manually and separately exercise controlled readiness classification cases. Do not change V2 status from Completed unless its original automated assessment acceptance criterion itself is disproven.

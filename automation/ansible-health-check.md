# Ansible Health Check

**Skills demonstrated:** Linux | SSH | Ansible | systemd | Docker | Storage checks | Troubleshooting

## Project Overview

I use my Mac as an Ansible controller to run a read-only health check against my Ubuntu homelab server.

The goal is to collect a consistent snapshot of the server's health without making configuration changes.

This helps me practice infrastructure automation while keeping routine checks safe and repeatable.

## Environment

### Controller

- macOS
- Ansible
- OpenSSH

### Managed Host

- Ubuntu Server
- SSH key authentication
- Docker / Docker Compose
- systemd
- Tailscale
- mounted storage

The Ansible project lives under approximately:

```text
~/ansible-homelab/
```

## Read-Only Design

The health check is intentionally designed to inspect the system rather than modify it.

A successful run looks similar to:

```text
ok=12
changed=0
unreachable=0
failed=0
```

For this type of playbook, `changed=0` is a positive result. It means Ansible gathered information and performed checks without changing the server.

## What the Check Is For

The playbook is intended to help answer questions such as:

- Is the server reachable over SSH?
- Are expected services running?
- Are any systemd units failed?
- Are Docker workloads healthy?
- Is storage mounted and available?
- Is there enough disk space?
- Is the network path functioning?
- Are there obvious alerts that need deeper investigation?

## Why Ansible

I could run each command manually, but Ansible gives me a repeatable way to perform the same health checks in the same order.

```text
Mac
 |
 | Ansible over SSH
 v
Ubuntu Server
 |
 +-- systemd checks
 +-- Docker checks
 +-- storage checks
 +-- network checks
 +-- other health checks
```

## Interpreting the Recap

### `ok`
Tasks that completed successfully without making a change.

### `changed`
Tasks that modified the managed host. For this read-only playbook, `changed=0` is expected.

### `unreachable`
Ansible could not establish the required connection to the host.

### `failed`
A task ran but failed.

A clean result should end with:

```text
unreachable=0
failed=0
```

## Troubleshooting Value

One run reported:

```text
Systemd: ALERT - 1 failed
```

I narrowed that alert to `fwupd-refresh.service` rather than assuming the entire server was unhealthy.

Another incident involved:

```text
Permission denied (publickey)
```

Manual SSH testing showed the server and key were valid, and the actual problem was that the key was not loaded into the local SSH agent.

## Safety Principle

Routine health checks should avoid making changes unless a real issue has been identified and a change is intentionally approved.

Monitoring and remediation are different jobs: first identify the problem, then perform a deliberate repair.

## What I Learned

- Automation can be useful without being destructive.
- For a read-only health check, `changed=0` is a good result.
- A health check should narrow the failure domain instead of only printing data.
- Application-specific verification still matters even when infrastructure checks pass.

## November 29, 2026 — Post-Maintenance Validation

The existing Ansible playbook was run from the Mac after targeted Docker cleanup, package updates and a controlled Ubuntu kernel reboot:

```bash
ansible-playbook -i ~/ansible-homelab/inventory.ini ~/ansible-homelab/homelab-health-check.yml
```

Actual reported recap:

```text
server1: ok=12 changed=0 unreachable=0 failed=0
```

The dashboard reported root usage **77%**, photo storage **35%**, backup storage **12%**, nine running Docker containers, Tailscale OK, the weekly backup timer active, zero failed systemd units and zero available package updates. Separate post-reboot verification confirmed the five maintenance timers and no remaining reboot requirement.

See the [November 29 maintenance report](../maintenance/ubuntu-maintenance-2026-11-29.md) and the [Travel Check Checklist](../docs/travel-check-checklist.md).

## December 1, 2026 — Docker Application Update Checker Added

Extended, rather than replaced, the existing Mac-controlled Ansible playbook. Added `docker-update-check.py` for read-only Docker Hub/GHCR registry metadata inspection, architecture-specific image comparisons, staged versus deployed detection, and application-group counting separate from APT.

The helper reports **OK**, **AVAILABLE**, **STAGED**, **UNKNOWN** and **PROTECTED**. Immich stable **patch-only** checks are restricted to the currently installed major/minor series. PostgreSQL and Valkey are intentionally excluded. No containers were automatically deployed.

A documented [Docker digest comparison incident](../troubleshooting/docker-containerd-image-digest-comparison.md) was resolved by matching OCI manifests, validated SHA-256 configuration metadata, filesystem layers and full configurations (including health checks). See the [checker design](docker-application-update-checker.md).

Final December 1 run around 9:25 PM PST:

```text
ok=14 changed=0 unreachable=0 failed=0
skipped=0 rescued=0 ignored=0
APT updates: 0
Docker application updates: 0
Unknown checks: 0
5 monitored application groups: OK
PostgreSQL / Valkey: PROTECTED
Root disk: 84% used — ALERT
```

**Not yet verified:** simulated registry-outage/failure-path handling. **Travel readiness expansion remains separate and unimplemented**.

## December 7, 2026 — Separate Ansible Health-Check V2 (Verified)

The earlier planned readiness expansion was **implemented as a separate playbook and Python helper**, not a replacement or edit of the existing source:

- `homelab-health-check-v2.yml`
- `homelab-readiness.py`

Original `homelab-health-check.yml` and `docker-update-check.py` remain intact; backup copies were SHA-256 verified. V2 adds read-only storage, backup safety/freshness, Docker container, timer, persistent completion timestamp, systemd failure, Tailscale backend, reboot-state and Uptime Kuma monitor/heartbeat assessment.

Final **December 7 V2** results:

```text
Ansible tasks passed: 19
changed=0 unreachable=0 failed=0

Uptime Kuma: 7 UP / 0 DOWN / 1 UNKNOWN
Overall readiness: ATTENTION
```

Two problems were fixed during V2 testing: the local ED25519 SSH key had not been loaded into `ssh-agent`, and unexpected whitespace in a Pi-hole monitor name caused a false missing-monitor classification. Neither required weakening server SSH security or changing Pi-hole DNS.

**Project #20 completed** for the original automated readiness assessment scope. **Manual off-LAN connectivity** and testing every readiness classification branch remain outstanding. Project **#60 public source-code publication remains planned** and is not authorized by this documentation change.

See [V2 implementation case study](ansible-health-check-v2.md) and [December 7 maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-07.md).


## Historical proposal — Travel Readiness Report (subsequently implemented separately as V2)

A proposed extension would summarize all five maintenance timers, latest weekly full-backup and daily DB-replication results, last Immich patch-image preparation, reboot-required status, all nine expected Docker containers (respecting Portainer's lack of a health check), root-storage warning thresholds, failed systemd units, and Tailscale.

The future display could provide **READY / ATTENTION / NOT READY**, but only when critical items such as backup freshness and off-home-Wi-Fi Tailscale/SSH access are actually verified. This is **not** an installed playbook enhancement or a verified travel-ready result.

## December 8 — V3-compatible read-only check

A distinct [V3 compatibility case study](ansible-health-check-v3.md) records the 12-second sudo-rs native privilege-escalation timeout, successful reuse of the one-prompt interactive sudo workflow, `no_log` password handling, 19 clean tasks, and readiness ATTENTION. The **original** playbook was preserved. Publication of the sanitized V3-compatible source remains **in progress** under #60.

## Result

The playbook gives me a repeatable, read-only way to assess the homelab from my Mac and a consistent starting point for troubleshooting SSH, systemd, Docker, storage, and network problems.

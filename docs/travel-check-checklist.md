# Travel Check Checklist

**Purpose:** My standard safety checklist before vacations, road trips, extended weekends or other periods away from the homelab. This is a **manual operational runbook**. Items remain unchecked until verified for each actual trip.

**Baseline (November 29, 2026):** Ubuntu production host, nine Docker containers (eight healthcheck-healthy and Portainer running without a health check), five enabled maintenance timers, Immich photo and backup drives on separate storage, Tailscale/SSH remote administration.

**Use:** Work from top to bottom. Prefer a known-good server over last-minute experimental upgrades. If a critical verification fails, fix the issue **while still physically home**, or acknowledge the risk before departure.

## A. Before leaving home

- [ ] Run the read-only Ansible health-check playbook from the MacBook.
- [ ] Confirm `failed=0` and `unreachable=0` (and investigate any warnings).
- [ ] Verify all **nine expected production Docker containers** are running.
- [ ] Confirm expected container health checks pass; Portainer may have no configured health check, so check its availability separately.
- [ ] Check free space on the root filesystem.
- [ ] Verify **both** primary photo and secondary backup drives are mounted as the intended devices.
- [ ] Verify the latest **weekly Immich full backup** completed successfully.
- [ ] Verify the latest **daily database replication** completed successfully.
- [ ] Verify a recent database backup exists on **both** physical drives.
- [ ] Check compressed-backup integrity when appropriate.
- [ ] Confirm all **five** automation timers are enabled and active.
- [ ] Verify no unexpected backup, updater or maintenance service is running.
- [ ] Verify no failed systemd units need investigation.
- [ ] Check whether a reboot is required.
- [ ] Review pending updates **without installing them automatically**.

The most recent service result and file-integrity checks are **not substitutes for a complete restore test**.

## B. Remote access test

- [ ] Confirm Tailscale is connected on the Ubuntu server.
- [ ] Confirm Tailscale works on the MacBook and/or iPhone.
- [ ] Disconnect the remote device from home Wi-Fi and verify it can reach the server **through Tailscale**.
- [ ] Confirm SSH key authentication works on that remote path.
- [ ] Confirm appropriate monitoring dashboards are reachable securely.
- [ ] Confirm remote Immich access works when needed.
- [ ] Confirm remote procedures use the Tailscale path rather than depending on the home's private LAN address.

Avoid editing SSH, firewalls, routing, or Tailscale settings just before departure.

## C. Immich backup safety

- [ ] Weekly full-library backup timer active.
- [ ] Daily database replication timer active.
- [ ] Last full backup reported no errors.
- [ ] Last DB replication reported no errors.
- [ ] Main photo disk mounted and not reporting concerning errors.
- [ ] Secondary backup disk mounted and not reporting concerning errors.
- [ ] Backup disk has adequate available capacity.
- [ ] No overlapping maintenance jobs.
- [ ] Deleted-file retention remains at the currently approved setting (**30 days** in the documented baseline).
- [ ] No high-risk migration or database/storage changes queued during the trip.

### Expected maintenance schedule

| Automation | Schedule (server local Pacific time) |
| --- | --- |
| Immich full-library backup | Sunday **03:00** |
| Immich database replication | Daily **03:30** |
| Immich patch-image preparation | Wednesday **04:00** |
| Ubuntu APT package-list refresh | Daily |
| Ubuntu unattended security updates | Daily |

**Important:** Immich patch-image preparation does **not** automatically deploy Immich. Eligible Ubuntu security updates can install unattended; OS **automatic reboot is disabled** per documented configuration. Review actual settings before travel.

## D. Hardware and physical check

- [ ] Ubuntu host, router and network switch have stable power.
- [ ] All Ethernet connections are securely seated.
- [ ] Intake/exhaust vents and fans are unobstructed.
- [ ] Server has safe ventilation.
- [ ] No obviously loose data or power connections.
- [ ] Drive status/temperature does not indicate a developing problem.
- [ ] Check UPS status **only if an applicable UPS is actually installed**.
- [ ] No untested rack, DAS or other experimental hardware connected before leaving.

## E. Changes to avoid just before travel

- [ ] Avoid Docker Engine/containerd upgrades without strong justification.
- [ ] Avoid unnecessary Immich, PostgreSQL or Valkey updates.
- [ ] Avoid ZFS pool, drive-layout or migration experiments.
- [ ] Avoid SSH/Tailscale/UFW/router changes.
- [ ] Avoid broad image/volume pruning.
- [ ] Avoid changes to backup retention or scheduled jobs.
- [ ] Avoid first-time deployment of new automations.
- [ ] Do not reboot without a clear need, pre-checks, and recovery plan.

A tested known-good state is generally safer than last-minute improvements.

## F. While traveling — read-only monitoring first

- [ ] Use Tailscale for secure remote access.
- [ ] Run Ansible health checks if practical and needed.
- [ ] Review Uptime Kuma alerts.
- [ ] Inspect Docker status and expected health.
- [ ] Monitor root and backup-disk free space.
- [ ] Review backup run results and recent logs.
- [ ] Investigate unusual errors before taking action.
- [ ] Record noncritical problems for after returning.

Do remote repairs only when necessary and when an appropriate safe recovery path exists.

## G. After returning home

- [ ] Run the Ansible health check.
- [ ] Inspect weekly full backups and daily DB replication completed during the trip.
- [ ] Review new systemd failures and journal warnings.
- [ ] Review storage growth and root-disk usage.
- [ ] Review any deferred Ubuntu/Docker updates.
- [ ] Verify Immich and other applications work.
- [ ] Investigate missed timers or failed backup jobs.
- [ ] Resume deferred maintenance only after checking backups and recovery access.
- [ ] Document new lessons or incidents in the GitHub portfolio.

## Ansible travel-readiness enhancement (future, NOT implemented)

Potential improvements to the existing [Ansible health check](../automation/ansible-health-check.md):

- Assess all **five** timers, not just weekly backup.
- Report latest full-backup and DB-replication results.
- Report latest patch-image preparation job result.
- Check reboot-required state.
- Verify the nine expected containers, while respecting Portainer's missing health check.
- Improve root-disk warning thresholds.
- Report failed systemd units and Tailscale status.
- Emit a clear **READY / ATTENTION / NOT READY** status, based on actual evidence.

**Do not label the system READY simply because services or timers are active**. Backup freshness and a genuinely tested off-LAN remote connection are critical.

This is a planning section only. No enhanced playbook or live travel dashboard was installed by documenting the idea.

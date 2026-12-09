# Previous README — Archived December 8, 2026

This is the repository landing page prior to the December 8 recruiter-facing redesign. The original dated milestones and descriptions are retained here as historical portfolio documentation. Current project statuses are maintained in [Project Status & Roadmap](PROJECT-STATUS.md).

---

# Johnny's Homelab

A hands-on homelab I use to build practical experience with Linux administration, Docker, networking, automation, monitoring, storage, security, and infrastructure troubleshooting.

This repository documents systems I have **built and operated**, along with clearly labeled **future architecture** I am designing as the lab grows.

The main portfolio story is not simply that I installed self-hosted services. It is that I built infrastructure, encountered real failures, isolated the affected layer, fixed the issue, made solutions persistent where appropriate, and verified the result.

## Project Dashboard

**[Johnny's Homelab — Project Status & Roadmap](docs/PROJECT-STATUS.md)** is the central register of completed work, projects in progress, items awaiting verification, research directions and blocked dependencies. **Updated December 7, 2026:** 60 tracked workstreams, each with a priority, last evidence date, concrete next action and completion gate.

**Start here before choosing the next project.** The **40 GiB online LVM root expansion** and **isolated representative Immich recovery** are now verified. Next: verify the December 9 scheduled Immich patch preparation and its maintenance heartbeat, review the one UNKNOWN Uptime Kuma monitor, and independently test off-LAN remote access. Projects #20 and #59 are now completed; source publication #60 remains planned. Hardware purchases remain on hold.

## December 7, 2026 — Post-Travel Recovery Verification, Ansible V2 and Maintenance

- **Automatic 30-day retention expiry verified** during the December 6 full backup: the November 1 expired retention directory was removed; newer directories remained, and a new December 6 directory appeared. Project **#59 completed (8/8 gates)**. [Backup/retention evidence](automation/immich-backup.md).
- **Genuine scheduled heartbeats observed** for the Sunday full backup and daily PostgreSQL replication (December 7 replication completed **03:31:37 PST**). Project **#15 still Pending Verification** until the December 9 patch-preparation heartbeat. [Notification architecture](automation/immich-maintenance-notifications.md).
- **Persistent weekly-backup completion timestamp repair verified:** December 6 backup ran **03:00:02–03:22:15 PST**, recorded the correct completion time, and backup freshness checks returned exit 0. Project **#7 remains Pending Verification** until the actual December 9 scheduled updater and its notification are checked. [Patch incident](troubleshooting/immich-patch-backup-timestamp-2026-12-02.md).
- [Expanded Ansible Health-Check V2](automation/ansible-health-check-v2.md) — **new separate** V2 playbook plus Python readiness helper; original health playbook and Docker checker preserved. Nineteen read-only Ansible tasks passed (`changed=0`, `failed=0`). Monitors: **7 UP, 0 DOWN, 1 UNKNOWN**; readiness **ATTENTION**, not READY. Project **#20 completed** for its original automated assessment scope. Source publication under **#60 remains Planned**.
- [Ubuntu/kernel and OpenGym maintenance](maintenance/ubuntu-docker-maintenance-2026-12-07.md) — installed **26 eligible** Ubuntu updates, deferred **four** phased GStreamer updates, rebooted safely onto **7.0.0-48-generic**, retained previous kernel and application rollback resources. Updated both OpenGym images and verified application functionality without redeploying other services or pruning Docker.
- **Final recorded December 7 snapshot:** root **52%**, photo **35%**, backup **12%**, nine containers running, failed systemd units **0**, Docker app updates **0**, Ubuntu phased updates **4**, Tailscale backend running, no reboot needed; readiness **ATTENTION**. Snapshot is dated evidence, not a live status claim.

## December 2, 2026 — Monitoring, Maintenance Alerts and Backup-Timestamp Repair

- [Patch-preparation timestamp failure case study](troubleshooting/immich-patch-backup-timestamp-2026-12-02.md) — the **December 2 scheduled job failed closed** because systemd omitted the previous weekly-backup completion timestamp. Persistent completion recording was installed, previous November 29 success reconciled, and a manual **no-update dry run passed**. Scheduled recovery remains **unverified**, with checks on December 6 and December 9.
- [Uptime Kuma and Portainer verification](services/monitoring-stack.md#december-2-2026--post-upgrade-functional-verification) — **Uptime Kuma 2.5.13** five original monitors operational; controlled manual iPhone alert received; automatic DOWN/UP alerts appeared on Mac, apparently via iPhone mirroring. **Portainer CE 2.45.4** UI/container management, logs and stats verified. Existing rollback and isolated recovery containers preserved.
- [Three Immich maintenance notification Push monitors](automation/immich-maintenance-notifications.md) — weekly backup, database replication and patch preparation use a reusable Python handler via systemd **OnSuccess/OnFailure**. Controlled UP/DOWN, recovery and error-isolation tests passed. **Real scheduled heartbeat verification is still pending** on December 3, 6 and 9.
- **December 2, 8:06 PM PST Ansible:** `ok=14 changed=0 unreachable=0 failed=0`, **root 49%**, nine production containers running. **One Docker application update AVAILABLE (OpenGym)** and **one failed systemd service** (the recorded December 2 patch updater failure). Do **not** claim zero Docker updates or zero failed systemd units.
- [Project Dashboard](docs/PROJECT-STATUS.md) preserves original project IDs and verification gates. No hardware purchases or production deployments were authorized by documentation.

## December 1, 2026 — Storage Recovery, LVM Expansion and Immich Disaster-Recovery Test

- [Online root LVM capacity expansion](maintenance/lvm-root-expansion-2026-12-01.md) — discovered unallocated VG space, approved a **40 GiB** online expansion, grew ext4 and LV without reboot or deleted Docker images. **84% → 48%** immediately after expansion; **49%** in the later final Ansible check, with about **47 GiB free** after expansion.
- [Isolated Immich disaster-recovery case study](troubleshooting/immich-disaster-recovery-2026-12-01.md) — restored an **118 MiB** PostgreSQL backup (v3.4.1) into an isolated stack, verified **85 tables**, **8 extensions** and **20,733 database asset records**, physically recovered **10 original photos** and verified all **10** through authenticated Immich API retrieval with SHA-256 matching.
- [Repeatable isolated recovery runbook](docs/immich-recovery-runbook.md) — includes strict no-production-mount gates, compatible image/database checks, test workflow and explicit limitations.
- **Deleted-file retention sample:** independently recovered one retained **1440 × 1920** JPEG (**744 KB** disk usage), checksum matched source; **automatic 30-day directory expiration is still unverified** until the scheduled December 6 backup.
- **Rollback preserved:** two stopped Portainer/Uptime Kuma rollback containers, their image IDs, five application rollback image tags and Immich Server/ML versions **v3.4.0–v3.4.2**.
- **Final 10:40 PM PST read-only Ansible:** `ok=14 changed=0 unreachable=0 failed=0`; **root 49%** used, nine production containers running, all eight configured health checks passed, no failed systemd units, no available APT/Docker updates. This was a point-in-time verification, not live status.
- **Scope boundary:** Representative application/database/photo recovery passed. A **full photo/video library, external library, complete boot SSD restore and second independent recovery exercise remain untested**.

## December 1, 2026 — Immich Retention Verification

**Update at 9:57 PM PST:** Sample retained-photo restoration succeeded (one JPEG, 1440 × 1920, 744 KB; SHA-256 matched). Production Immich containers stayed healthy. This establishes **sample recoverability**, not scheduled retention expiration. See the [backup documentation](automation/immich-backup.md).

The weekly backup's **30-day deleted-file retention configuration** was checked without altering any files. The independent backup disk was mounted and November 29 backup succeeded. Retention contained **7,513 files (7.0 GB)** across **six dated directories**. Cleanup uses **top-level directory modification times** and `find -mtime +30`; **no directories were old enough to expire** at the check.

**Pending:** Observe the **December 6 scheduled 03:00 backup** and verify the expected November 1 directory expiration, preservation of newer directories, backup success and Immich health. This remains a prediction until confirmed. The **30-day policy stays unchanged**; a 60-day extension remains research only. See [Immich Backup Automation](automation/immich-backup.md) and the [Project Roadmap](docs/PROJECT-STATUS.md).

## December 1, 2026 — Docker Update Checker and Production Application Maintenance

- [Ansible Docker Application Update Checker](automation/docker-application-update-checker.md) — added **read-only** Docker Hub/GHCR application-group checks, platform-specific image comparisons and **OK / AVAILABLE / STAGED / UNKNOWN / PROTECTED** statuses to the existing playbook. PostgreSQL/Valkey remain protected.
- [Docker/containerd digest comparison case study](troubleshooting/docker-containerd-image-digest-comparison.md) — corrected false AVAILABLE results for locally staged Immich v3.4.2 images using registry configuration SHA-256, platform metadata, 26/11 image layers and complete configuration/healthcheck comparisons.
- [Production upgrades and backup validation](maintenance/ubuntu-docker-maintenance-2026-12-01.md) — manually upgraded Immich **v3.4.2**, Uptime Kuma **2.5.13**, Portainer CE **2.45.4**, OpenGym **1.4.5**, Pi-hole Docker **2026.11.0**, plus `jq`/`libjq1`. PostgreSQL/Valkey were **not upgraded**.
- **Scheduled backup evidence:** November 29 weekly full Immich backup and December 1 scheduled database replication succeeded. A **representative isolated recovery** was subsequently completed later December 1, but **full-library photos/video restoration remains untested**.
- **Final Ansible:** `ok=14 changed=0 unreachable=0 failed=0`; APT 0 / Docker application updates 0 / unknown comparisons 0. Nine running containers; eight healthy; Portainer running and API reachable.
- **Historical pre-expansion alert:** root reached **84% used / 8.4 GB available** immediately after upgrades. **Resolved later that night** by online LVM expansion; final root reading **49%**. Monitoring UIs/notification delivery remain open; rollback images were preserved.

## November 29, 2026 — Docker Cleanup, Kernel Maintenance and Travel Readiness

- [Targeted Docker cleanup and controlled Ubuntu maintenance](maintenance/ubuntu-maintenance-2026-11-29.md) — identified accumulated containerd/Docker storage; removed five stopped containers and four obsolete images **without deleting volumes** or staged Immich images
- Root filesystem usage improved **81% → 77%**; available space approximately **9 GB → 12 GB**
- Upgraded Docker Engine to **29.10.1**, Buildx to **0.39.1**, Compose to **5.8.1**, and installed reviewed Ubuntu updates
- Rebooted to **kernel 7.0.0-44-generic** after safety checks. Docker, containerd, Tailscale, SSH and five timers recovered; nine containers running (**eight healthy; Portainer running without health check**)
- Mac Ansible verification: `ok=12 changed=0 unreachable=0 failed=0`; failed systemd units **0**, updates **0**, reboot no longer required
- [Travel Check Checklist](docs/travel-check-checklist.md) — permanent pre-trip, off-LAN remote access, backup, hardware, and return-home runbook. [Enhanced Ansible readiness reporting](automation/ansible-health-check.md#planned-improvement--travel-readiness-report-not-implemented) is **planned only**

## November 11–13, 2026 — Automation, Security and Recovery Milestones

- [Ubuntu unattended security upgrades](security/ubuntu-unattended-upgrades-2026-11-13.md) — daily approved Ubuntu security packages, automatic reboot disabled; November 13 unattended package installation verified
- [Immich patch-only image preparation](automation/immich-patch-preparation.md) — official stable patch-only selection, backup prerequisites, safe failure-path tests and scheduled Wednesday preparation; **no automatic deployment, first scheduled pull not yet observed**
- [Immich daily database backup replication](automation/immich-database-replication.md) — separate-drive, integrity-checked, temporary-file copies at 03:30 daily; manually tested, next scheduled run pending observation
- [Controlled Ubuntu package upgrades and reboot recovery](maintenance/ubuntu-maintenance-2026-11-13.md) — Buildx, Compose, containerd, Tailscale, GTK; verified SSH socket activation, container recovery and five active timers
- **Latest container verification:** nine running after reboot; **eight healthy**, while Portainer was **running without a health check**. Immich **v3.4.1**. Full restore and future scheduled runs remain unverified.

## November 10, 2026 — Verified Maintenance & Tooling

- [Immich v3.4.0 upgrade — GHCR IPv6 troubleshooting](troubleshooting/immich-3.4.0-ghcr-ipv6-2026-11-10.md) — isolated IPv6 registry download resets, used and reversed a temporary IPv6 workaround; four Immich containers healthy and API version verified
- [Immich backup verification](automation/immich-backup-verification-2026-11-10.md) — scheduled/manual jobs, destination UUID, gzip and SHA-256 checks, rsync reconciliation; **no full restore test claimed**
- [Read-only security audit](security/audit-2026-11-10.md) — UFW, IPv4/IPv6 Docker filtering, SSH, nine containers' privilege flags; external exposure review remains pending
- [Ubuntu package maintenance](maintenance/ubuntu-updates-2026-11-10.md) — 10 updates, Tailscale 1.104.6 and no remaining APT upgrades at the final check
- [Mac Docker Desktop and Homelable standalone](projects/homelable-mac-2026-11-10.md) — Apple Silicon Docker Engine 29.9.3, local loopback-only frontend UI; **not deployed on Ubuntu**

## Featured Troubleshooting

1. [Immich External-Library Re-Indexing — Validation Pending](troubleshooting/immich-external-library-reindexing.md) — PostgreSQL asset IDs, Docker mounts, scheduled scans, automation isolation
2. [Docker Firewall / DOCKER-USER](troubleshooting/docker-firewall.md) — Docker, UFW, iptables, systemd, reboot verification
3. [Ansible SSH-Agent Failure](troubleshooting/ansible-ssh-agent.md) — SSH authentication, `ssh-agent`, Ansible verification
4. [fwupd systemd Troubleshooting](troubleshooting/fwupd-refresh.md) — service status, logs, direct command testing, verification
5. [Storage Mount Troubleshooting](troubleshooting/storage-mounts.md) — `lsblk`, `df`, mount-state reasoning
6. [Nextcloud Compose Troubleshooting](troubleshooting/nextcloud-compose.md) — Docker Compose/YAML debugging
7. [Pi-hole Port 53 Troubleshooting](troubleshooting/pihole-port-53.md) — DNS listeners, socket binding, `ss`

## Featured Automation

1. [Immich Backup Automation](automation/immich-backup.md) — weekly rsync-based backup/synchronization, retention, systemd
2. [Ansible Health Check](automation/ansible-health-check.md) — read-only infrastructure checks over SSH
3. [Ubuntu Update Checker + Notifications](automation/update-checker.md) — systemd, monitoring, ntfy/iPhone notification path
4. [Immich Burst Review Automation](automation/immich-burst-review.md) — Bash, SQL, PostgreSQL, Python, REST API, state tracking
5. [Docker Monitoring Network Repair](networking/docker-networking.md) — Docker DNS, user-defined networks, persistent systemd repair
6. [Mac Homelab Dashboard Launcher](automation/mac-dashboard.md) — shell scripting, symlinks, PATH, workflow automation

## Operations Runbooks

- [Travel Check Checklist](docs/travel-check-checklist.md) — repeatable checks before leaving home, while traveling, and after returning; manual checklist, not a completed automated readiness assessment
- [November 29 Maintenance and Reboot Report](maintenance/ubuntu-maintenance-2026-11-29.md) — verified disk-space cleanup, upgrades and recovery

## Current Architecture & Services

- [Current Homelab Architecture](architecture/current-homelab.md)
- [Homelab Architecture Diagrams](architecture/diagram.md)
- [Homelab Monitoring Stack](services/monitoring-stack.md)
- [Pi-hole DNS Filtering](services/pihole.md)
- [Tailscale Remote Access](networking/tailscale.md)

## Future / In-Progress Architecture

- [Lenovo M720q NAS Controller — TrueNAS Installed; DAS Pending](projects/lenovo-m720q-nas/README.md) — [November 6 installation milestone](projects/lenovo-m720q-nas/progress-2026-11-06.md); no data pool or external storage
- [Future NAS Architecture](architecture/future-nas.md) — TrueNAS controller configured for initial LAN access; **NAS storage expansion and production migration not deployed**
- [Network Watchdog Design — In Progress](automation/network-watchdog.md) — **in development, not yet presented as fully deployed**
- Future Immich/Jellyfin compute and 2.5 GbE rack design remain part of the planned architecture

## Current Environment

### Main Server

- Ubuntu Server
- Intel Core i5-9100F
- 8 GB RAM
- 120 GB SSD — operating system
- 1 TB HDD — Immich photo storage
- 256 GB SSD — additional application/storage use
- 1 TB HDD — Immich backup

### Core Technologies

- Linux / Ubuntu Server
- Docker / Docker Compose
- systemd
- Ansible
- Bash
- SSH
- Tailscale
- UFW / iptables
- Samba
- rsync

## Current Services

- **Immich v3.4.2** — self-hosted photo management (API and four container health checks verified December 1)
- **Uptime Kuma** — service availability monitoring
- **Netdata** — system performance monitoring
- **Portainer** — Docker management
- **Cockpit** — Linux host administration
- **Pi-hole** — DNS-level filtering
- **Samba** — SMB file sharing
- **Tailscale** — remote network access

## Separate Mac-Only Tooling

- **Homelable standalone frontend** — launched November 10 in Docker Desktop on the Mac at `127.0.0.1:3000` for visualization experiments. Default demo diagram loaded. No Ubuntu deployment, backend, scanner, rack canvas completion, or monitoring replacement is claimed.

## Previously Deployed Services

- **Nextcloud** — previously operated as a Docker Compose stack, removed from the Ubuntu homelab on November 6, 2026 during the transition toward dedicated storage and compute nodes. The [Nextcloud Compose troubleshooting case study](troubleshooting/nextcloud-compose.md) remains as historical project evidence.

## Current Automation

- Daily Ubuntu unattended security updates (Ubuntu-approved origins, no automatic reboot)
- Daily Immich database-backup replication at 03:30 (**December 1 scheduled execution verified**)
- Wednesday 04:00 Immich **patch-image preparation only**; application deployment remains manual (first scheduled run awaiting observation)
- Read-only Ansible health checks
- Weekly rsync-based Immich backup/synchronization with `systemd` scheduling and retention
- Immich burst-photo review workflow
- Persistent Docker firewall rules
- Persistent Docker monitoring-network repair
- Ubuntu update/reboot attention checks with monitoring/notification integration
- Service and network health monitoring
- Mac dashboard launcher

The custom **Network Watchdog** is documented separately as **In Progress** rather than as a completed deployment.

## November 6, 2026 — Final Docker Health Check

After restoring Ethernet connectivity to the Ubuntu server, a later verification confirmed **all 9 Docker containers healthy**, including Immich components, Pi-hole, Uptime Kuma, Portainer, and both OpenGym containers. This replaces the earlier intermediate observation that the OpenGym containers were still in `health: starting`.

See the [November 6 NAS and Ubuntu verification report](projects/lenovo-m720q-nas/progress-2026-11-06.md).

## November 13, 2026 — Post-Reboot Container & Timer Verification

A controlled Ubuntu reboot following a libc security update recovered all nine containers. Eight reported `healthy`; **Portainer was running without a configured health check**, which is not equivalent to `healthy`. The five enabled/active timers were: APT daily refresh, unattended security upgrades, weekly Immich full backup, daily Immich DB replication, and Wednesday patch-image preparation. See the [maintenance and recovery report](maintenance/ubuntu-maintenance-2026-11-13.md).

## November 29, 2026 — Latest Maintenance Verification

After the targeted Docker cleanup and controlled kernel reboot, all **nine** containers were running, with **eight** reporting healthy and Portainer running without a defined health check. The five maintenance timers were enabled and active, and a read-only Ansible run returned `ok=12 changed=0 unreachable=0 failed=0`. See the [November 29 report](maintenance/ubuntu-maintenance-2026-11-29.md). No disaster-recovery restore test or new automated travel-readiness check is claimed.

## December 1, 2026 — Latest Application Verification and Storage Alert

The new Ansible Docker application checker reported all five monitored application groups **OK**, with APT/Docker/UNKNOWN counts all **0**. **Portainer had no Docker health check** but was running and responded to an API test. Uptime Kuma's individual monitors, notifications, and both monitoring UIs still need manual validation. Root filesystem usage **was 84% (8.4 GB free) at the earlier post-upgrade check**. It was later resolved via approved **40 GiB online LVM expansion** (48% immediately after, 49% at 10:40 PM). Rollback images remained preserved; application UI/notification validation is still open.

## Monitoring Philosophy

I use multiple tools because each answers a different question:

- **Uptime Kuma:** Is the service reachable?
- **Netdata:** What is the host doing right now?
- **Portainer:** What is happening inside Docker?
- **Cockpit:** What is happening on the Linux host?

A running container does not necessarily mean the application inside it is healthy. Logs, storage, databases, networking, dependencies, and the user-facing endpoint may still need verification.

## Storage & Backups

Important current mount points include:

```text
/mnt/photos
/mnt/storage
/mnt/immich-backup
```

I verify storage with tools such as:

```bash
lsblk
df -h
```

because a mount-point directory existing does not prove the intended disk is actually mounted.

The existing full-library Immich backup continues Sunday at 03:00 with 30-day deleted-file retention. A separate [daily database replication job](automation/immich-database-replication.md) runs at 03:30; its **December 1 scheduled execution** successfully replicated and verified a new PostgreSQL backup. The [November 10 pre-upgrade verification](automation/immich-backup-verification-2026-11-10.md) documented the successful November 8 scheduled job, matching database-backup SHA-256 hashes, backup-integrity and rsync checks, and a successful manual systemd run. On December 1 an **isolated representative PostgreSQL plus ten-photo application-level recovery succeeded**; a **full-library restore, video recovery and boot SSD restoration remain untested**. Initial validation of the revised backup error-recovery behavior is incomplete. Longer retention, optional daily copy-only synchronization, and periodic restore testing are documented as **future improvements**, not current deployment.

## Troubleshooting Approach

For larger incidents I document:

1. Problem
2. Environment
3. Investigation
4. Root cause
5. Fix
6. Verification
7. Lessons learned

Examples of sanitized proof already included in case studies include:

```text
ok=12
changed=0
unreachable=0
failed=0
```

and:

```text
0 loaded units listed.
```

The next presentation improvement is adding selected sanitized screenshots/output where they provide stronger evidence than prose alone.

## Future Architecture

The future storage/rack design is clearly separated from the current lab.

Current direction includes:

```text
Router
   |
2.5 GbE Switch
   |
   +-- NAS
   +-- Immich / Jellyfin Compute
   +-- Network Infrastructure
   +-- Monitoring / Management
```

The purchased Lenovo M720q now boots **TrueNAS SCALE 25.10.x** from a verified SanDisk SATA SSD and was accessible through its web interface over Ethernet on November 6. **No data pool, SAS HBA, external drives, or NAS shares exist yet.** The current preferred *research* design uses a shelf-mounted **five-bay hot-swap cage** with optional later expansion. See the [NAS controller project](projects/lenovo-m720q-nas/README.md) and [November 6 progress report](projects/lenovo-m720q-nas/progress-2026-11-06.md). Purchases for the remaining hardware remain on hold.

## What I'm Learning

This homelab is helping me develop practical experience with:

- Linux system administration
- SSH and remote administration
- Docker and container networking
- systemd services and timers
- Ansible
- Bash automation
- monitoring and logs
- storage and mounts
- backup design
- firewall configuration
- DNS
- layered troubleshooting
- infrastructure design
- verifying changes instead of assuming they worked

My goal is not to present myself as a senior systems engineer. The goal is to show credible hands-on junior infrastructure/IT experience and a methodical approach to learning and troubleshooting.

---

> This repository contains sanitized documentation from my personal homelab. Credentials, private keys, API keys, tokens, secret webhook URLs, private ntfy topics, Wi-Fi/router credentials, public WAN addresses, and secret-bearing `.env` files are intentionally excluded.

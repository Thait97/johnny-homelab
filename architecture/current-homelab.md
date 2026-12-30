# Current Homelab Architecture

This document describes the current state of my homelab and how the main systems, services, storage, monitoring, and remote-access components fit together.

The environment is actively evolving, but this page reflects the systems I currently operate rather than future planned infrastructure.

## Main Server

The primary homelab server runs Ubuntu Server and hosts most of the current workloads.

### Hardware

- Intel Core i5-9100F
- 8 GB RAM
- 120 GB SSD — Ubuntu Server operating system
- 1 TB HDD — Immich photo storage
- 256 GB SSD — additional application/storage use
- 1 TB HDD — Immich backup storage

### Operating System

- Ubuntu Server
- Docker
- Docker Compose
- systemd
- SSH
- UFW

## Storage Layout

Current storage is split across multiple drives based on workload.

```text
120 GB SSD
└── Ubuntu Server OS

1 TB HDD
└── /mnt/photos
    └── Immich photo library

256 GB SSD
└── /mnt/storage
    └── application/storage data

1 TB HDD
└── /mnt/immich-backup
    └── Immich backup
```

Important mount points:

```text
/mnt/photos
/mnt/storage
/mnt/immich-backup
```

I verify that storage is actually mounted using:

```bash
lsblk
df -h
```

This is important because the existence of a mount-point directory does not necessarily mean that the underlying drive is mounted.

## Docker Workloads

Several self-hosted applications run using Docker and Docker Compose.

Current services include:

- Immich **v4.0.0** (API and functionality verified December 19, 2026; previous v3.4.2 checkpoint December 1)
- Uptime Kuma
- Netdata
- Portainer
- Pi-hole

Docker Compose is used to manage application stacks and their supporting components.

Common administrative commands include:

```bash
docker ps
docker compose ps
docker compose pull
docker compose up -d
docker compose logs
```

One lesson I have learned is that a running container does not automatically mean the application itself is healthy.

I also verify:

- application web interfaces
- logs
- storage mounts
- databases
- caches
- network connectivity
- dependent services

## Immich

Immich is one of the main applications in the environment.

It provides self-hosted photo management and stores its main photo data on the dedicated photo drive.

```text
/mnt/photos/Immich
```

I have worked with:

- Docker Compose updates
- database backups
- storage verification
- container health checks
- application verification
- photo-loading verification
- custom automation

Immich is also protected by a separate backup process using another physical drive.

The [November 10 upgrade case study](../troubleshooting/immich-3.4.0-ghcr-ipv6-2026-11-10.md) documents resolution of an IPv6-related GHCR image-pull failure; IPv6 was restored after upgrading and four Immich containers were healthy at verification.

## December 29, 2026 — Latest observed infrastructure state

The December 29 Build maintenance handoff reports **Ubuntu kernel 7.0.0-56-generic** and NVIDIA **620.85.02** after controlled reboot. Immich API and GPU functionality passed the immediate checks; **nine containers were running**, **10 Uptime Kuma monitors were UP**, and **zero failed systemd services or pending APT/Docker updates** were reported. This is a dated snapshot rather than an assertion of live health.

**OpenGym** web and API images were updated together with preserved rollback tags and a consistent application storage backup. Both containers were healthy, but **manual prior-user-data validation is pending**. Temporary GHCR download hostname override was removed; no lasting change to IPv6, DNS or UFW. [Maintenance details](../maintenance/ubuntu-docker-maintenance-2026-12-29.md).

**Storage:** Root SSD **71% used / 27 GiB available**; photo HDD **35% / 573 GiB available**; backup HDD **13% / 762 GiB available**. Backup HDD SMART caution persists at **20 unchanged reallocated sectors**. Weekly backup verified December 27 with a deliberate Immich service pause; [timing analysis](../troubleshooting/immich-backup-timeout-2026-12-27.md).

The read-only [Immich re-upload study](../docs/immich-reupload-guard-research.md) records **six baseline comparisons** through December 29. **Re-upload Guard (#77) is planned, not deployed**.

## December 21, 2026 — Subsequent application and automation snapshot

After the December 19 controlled v4 migration, the December 21 maintenance checkpoint reported **Immich v4.0.1** (Server and Machine Learning v4.0.0 were the earlier migration checkpoint). Pi-hole **Core 6.7, Web 6.6.2 and FTL 6.9.1**, **nine production containers running** and **10/10 Uptime Kuma monitors UP** were reported. **Five Ubuntu APT updates** had been installed; zero remaining APT/Docker updates and zero failed systemd services were reported. This is a **historical operating snapshot**; the version state below in older sections is retained as historical evidence where dated.

Three separate existing Immich review automations (Burst, Screenshot and TikTok) were verified with **659 total review-album entries** on December 21; these curation workflows do not implement mobile re-upload blocking. [Automation suite and publication assessment](../automation/album-automations-publication-readiness.md).

A proposed **Immich Re-upload Guard** (#77) remains **Planned**, separate from production. Its only confirmed output is controlled December 20–21 reproduction of same-checksum photo re-uploads under new asset IDs. No proxy, filter or registry has been deployed. [Research and safety boundaries](../docs/immich-reupload-guard-research.md).

**Remaining observations:** USB backup HDD SMART CAUTION with 20 known reallocated sectors; root storage approximately **70%** used; external remote-access verification unknown. [Maintenance record](../maintenance/ubuntu-docker-maintenance-2026-12-21.md).

## December 19, 2026 — Current production state and new automation layers

The December 19 operator handoff documents **Immich Server and Machine Learning v4.0.0** on Ubuntu with **PostgreSQL 14.19 and Valkey 9 unchanged**, all **four Immich containers healthy**, nine total containers running, and confirmed user-facing application functionality. Netdata user package is **2.13.1** and the NVIDIA GTX 1650 driver is **620.73.04**. This is a **dated verified state** and not an assertion of continuously live health.

```text
Ubuntu production host
  |-- Immich Server + ML v4.0.0
  |     |-- PostgreSQL 14.19 and Valkey 9 (unchanged)
  |     '-- Primary media storage / independent backup processes
  |-- Docker services (9 running at Dec 19 verification)
  |-- SMART disk monitoring (every 30 minutes)
  |-- NVIDIA GPU monitoring (every 5 minutes)
  |     '-- Uptime Kuma Push alerting and recovery notifications
  |-- Daily health report #76 (19:00 Pacific)
  |     |-- Local Ansible V3 + Python summaries -> phone/ntfy
  |     '-- Bounded local logs: configured 90 days / 512 MiB
  '-- Encrypted configuration backup #62 (20:00 Pacific)
        |-- GPG public-key encryption; private keys kept separate
        |-- Primary SSD archive -> secondary HDD replication
        '-- Status at 19:21 checkpoint: PENDING scheduled verification
```

**#76:** Genuine December 19 19:00 run succeeded (19/19 Ansible tasks; 9/9 containers and 10/10 Uptime Kuma monitors UP). The report's overall **CAUTION** comes from an existing USB backup HDD SMART warning. Configured 90-day retention does not prove naturally aged expiration.

**#62:** Encryption, prototype recovery and manual verification passed. The genuine 20:00 scheduled execution, final SSD/HDD archive equality, final MacBook recovery and Immich v4 manifest coverage remained **unverified at the handoff timestamp**. This backup **does not include full databases, Docker volumes or personal photo data**.

**GPU:** Approximately 48 hours without recurring matching Nouveau errors after NVIDIA migration and implemented five-minute monitoring. Actual original driver root cause and physical GPU condition remain unproven.

**Post-v4 checks:** Actual scheduled backup and media-review runs, ML models and custom API automation compatibility require further confirmation. PostgreSQL 14→19 is deferred.

[Daily health-report architecture](../automation/daily-homelab-health-report.md) · [Encrypted configuration backup design](../automation/encrypted-configuration-backups.md) · [Immich v4 migration report](../maintenance/immich-v4-upgrade-2026-12-19.md) · [GPU incident follow-up](../troubleshooting/nouveau-gpu-timeout-2026-12-17.md).

## Deployed backup architecture — verified December 13, 2026

```text
                         Ubuntu / Immich
                       Primary photo HDD
                              |
                 +------------+-------------+
                 |                          |
        Weekly full-library          Daily copy-only media
       Sunday 03:00 Pacific         Mon–Sat 05:00 Pacific
                 |                          |
                 +------------+-------------+
                              |
                      Independent backup HDD
                              |
                      90-day retention
                        (-mtime +90)

  Native PostgreSQL backups -> independent daily replication
  Weekly backup success -> persistent completion timestamp
  Weekly/DB/patch jobs -> systemd Uptime Kuma Push notifications
```

**Verified:** Dec 13 weekly backup **03:00:02–03:32:54 PST** successful, active 90-day retention, older Nov 8/Nov 10 folders preserved, new Dec 13 folder created, completion marker and safety validation passed. Dec 12 daily copy-only backup **05:00–05:02:35 PST** succeeded in apply mode with zero deletions across three configured media directories.

**Boundaries:** No observed actual expiration after >90 days; daily copy-only coverage limited to configured directories. The weekly systemd service's text description still references 30 days and needs an approved documentation/configuration follow-up. Historical Dec 13 snapshot includes one failed `fwupd-refresh.service`; four Immich containers healthy. Earlier dated descriptions below are preserved as historical snapshots.

[Detailed layered backup diagram](../docs/backup-architecture-2026-12-13.md).

## Immich Backup

The Immich photo library is backed up to:

```text
/mnt/immich-backup/Immich
```

The backup process uses:

- a custom shell script
- `rsync`
- a `systemd` service
- a `systemd` timer

The current schedule is weekly.

The backup design includes:

- mount checks
- free-space checks
- synchronization
- retention handling
- service verification

I manually tested the backup process before relying on the scheduled job. The [November 10 verification](../automation/immich-backup-verification-2026-11-10.md) additionally confirmed a successful November 8 scheduled backup, matching sampled PostgreSQL backup hashes, and a successful manual run. A full restoration test remains outstanding.

## November 11–13 Backup and Patch Safeguards

The Sunday full-library backup is supplemented by a new daily database replication timer at 03:30. The replication uses UUID/mount validation, a shared maintenance lock, gzip/source-copy checks and verified temporary-file renaming. Manual service execution succeeded; the first scheduled run after November 13 has not yet been observed. See [DB replication](../automation/immich-database-replication.md).

The Wednesday 04:00 Immich patch updater is a **preparation-only** service: it checks eligible stable patch releases and backup prerequisites, then prepares images for later manual deployment. Dry-run/service tests passed but the first real scheduled image-preparation run remains to be observed. See [patch preparation](../automation/immich-patch-preparation.md). **Immich was still v3.4.1 after the reboot**.

## Previous Service — Nextcloud (Removed November 6, 2026)

I previously operated Nextcloud through a Docker Compose stack with MariaDB, Redis, and cron. I removed Nextcloud from the active Ubuntu deployment on November 6, 2026 while reorganizing the homelab around dedicated storage and compute systems.

The earlier [Nextcloud Compose troubleshooting case study](../troubleshooting/nextcloud-compose.md) is retained as historical learning evidence. Nextcloud is **not currently running** on this Ubuntu server.

## Monitoring

I use several monitoring and administration tools because each provides a different view of the system.

### Uptime Kuma

Used to monitor service availability and determine whether applications are reachable.

### Netdata

Used for live monitoring of:

- CPU
- memory
- disk activity
- network activity
- system performance

### Portainer

Used for Docker visibility and container management.

### Cockpit

Used for Linux host administration and system visibility.

Together, these tools provide both application-level and host-level monitoring.

## Docker Networking

I use a user-defined Docker network for monitoring-related services.

The network allows services such as Uptime Kuma and Portainer to communicate using Docker DNS names rather than depending on changing container IP addresses.

For example:

```text
uptime-kuma
    |
    └── portainer:9443
```

This helped reinforce the difference between container IP addresses and Docker service-name resolution.

## Firewall and Security

The server uses UFW for host-level firewall management.

I also learned that Docker-published ports require additional consideration because Docker creates its own iptables rules.

A persistent firewall solution was added using the:

```text
DOCKER-USER
```

chain.

The general policy is:

```text
Allow trusted LAN traffic
Allow Tailscale traffic
Allow established/related traffic
Drop unwanted forwarded Docker traffic
```

I verify firewall and listening behavior with commands such as:

```bash
sudo ufw status verbose
sudo iptables -S DOCKER-USER
sudo ss -lntup
```

A [read-only security audit on November 10](../security/audit-2026-11-10.md) inspected UFW, IPv4/IPv6 DOCKER-USER chains, SSH access policy, and container privileges. This was a local configuration assessment, not proof of complete external security.

## Remote Access

Tailscale provides remote network connectivity to the homelab.

I use Tailscale together with SSH for remote administration.

These are separate layers:

```text
Tailscale = secure network path
SSH       = remote shell
```

This separation has been important when troubleshooting remote-access problems.

## Ansible

My Mac acts as an Ansible controller for the homelab.

I currently use Ansible for read-only server health checks.

A healthy read-only run should return results similar to:

```text
changed=0
unreachable=0
failed=0
```

For a health-check playbook, `changed=0` is desirable because it means the playbook inspected the system without modifying it.

## December 1, 2026 — Application Upgrade, Update Checks and Root Capacity Alert

Implemented a new read-only Docker registry image checker as part of Mac Ansible, with five monitored application groups and a **STAGED** state for downloaded but not deployed images. The final 14-task read-only Ansible run reported `changed=0 failed=0 unreachable=0`, and no APT/Docker application/unknown updates. [Checker](../automation/docker-application-update-checker.md) | [Digest incident](../troubleshooting/docker-containerd-image-digest-comparison.md).

Manually updated Immich **v3.4.2**, Uptime Kuma **2.5.13**, Portainer CE **2.45.4**, OpenGym **1.4.5**, and Pi-hole Docker **2026.11.0**; PostgreSQL/Valkey remained unchanged. Nine containers running; eight healthy; Portainer API reachable without a Docker health check. Pi-hole DNS query test passed. [Maintenance record](../maintenance/ubuntu-docker-maintenance-2026-12-01.md).

**Open:** Root volume at **84%** used / **8.4 GB** free after retaining previous Docker images. Application UIs, individual Uptime Kuma monitors and notification delivery have not yet been validated. November 29 weekly full backup and December 1 scheduled daily DB replication **succeeded**, but no full restore was performed.

## November 29, 2026 — Docker Cleanup and Kernel Recovery

Targeted removal of five stopped containers and four obsolete images (no volumes) reduced root usage from **81% to 77%**. Docker Engine **29.10.1**, Buildx **0.39.1**, Compose **5.8.1**, and kernel **7.0.0-44-generic** were verified after upgrades and a controlled reboot. Nine containers recovered; eight reported healthy and Portainer was running without a defined health check. Docker, containerd, SSH socket, and Tailscale were active; all five maintenance timers remained enabled/active. The post-maintenance Ansible health check returned `ok=12 changed=0 unreachable=0 failed=0`.

Full details: [November 29 maintenance](../maintenance/ubuntu-maintenance-2026-11-29.md). A [Travel Check Checklist](../docs/travel-check-checklist.md) was documented; enhancing the Ansible playbook to automate travel readiness is still planned.

## November 13, 2026 — Controlled Reboot Verification

Following staged Docker/containerd and Tailscale upgrades and a `libc6` reboot-required marker, a controlled reboot succeeded. SSH remained accessible via enabled `ssh.socket`, even though `ssh.service` was disabled. Docker, containerd, and Tailscale recovered. All nine containers ran; **eight reported healthy while Portainer was running without a health check**. All five maintenance timers remained active. [Maintenance report](../maintenance/ubuntu-maintenance-2026-11-13.md).

## November 6, 2026 — Docker Verification

After reconnecting the Ubuntu server to Ethernet, an initial check found the two OpenGym containers still starting. A subsequent final check confirmed **all nine Docker containers healthy**, including both OpenGym containers and the Immich, Pi-hole, Uptime Kuma, and Portainer components. This is a point-in-time health-status result, not a claim that every application passed an independent end-to-end test.

## Current Architecture

```text
                     Internet
                        |
                     Router
                        |
                  Local Network
                        |
                  Ubuntu Server
                        |
        +---------------+---------------+
        |               |               |
      Docker          Storage        Monitoring
        |               |               |
   +----+----+      +----+----+      +---+---+
   |         |      |         |      |       |
 Immich   Pi-hole   Photos   Backup  Kuma  Netdata
   |                   |       |      |
   |                   |       |   Portainer
   |                   |       |
   +-------------------+-------+
               Local data

Remote administration:
Mac / iPhone
     |
  Tailscale
     |
    SSH
     |
Ubuntu Server
```

## What This Environment Has Taught Me

Operating this homelab has helped me develop practical experience with:

- Linux administration
- Docker and Docker Compose
- container networking
- storage and mount management
- backup automation
- systemd services and timers
- SSH
- Ansible
- monitoring
- firewall configuration
- remote access
- troubleshooting methodology

The biggest lesson has been that maintaining infrastructure requires more than getting a service to start.

A healthy system requires verifying the entire path:

```text
Host
→ Storage
→ Network
→ Container
→ Application
→ Dependencies
→ User access
```

That troubleshooting mindset is one of the main skills I am developing through this homelab.

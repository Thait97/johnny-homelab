# Johnny's Homelab

**Personal Linux infrastructure lab | IT support • IT operations • Junior systems administration**

I'm developing practical IT skills by operating and troubleshooting a self-hosted Ubuntu server. This repository documents what I configured, what failed, how I investigated it, and the evidence I used to verify fixes. It is a **personal homelab**, not a claim of enterprise employment or enterprise-grade reliability.

**Start here:** [Six technical case studies](docs/TECHNICAL-CASE-STUDIES.md) · [Project roadmap](docs/PROJECT-STATUS.md) · [Current architecture](architecture/current-homelab.md)

**Verified evidence:** [December 11 sanitized portfolio evidence](docs/portfolio-evidence-2026-12-11.md) — representative recovery, Ansible health checks and Docker registry troubleshooting.

## Technical skills demonstrated

| Area | Hands-on examples |
| --- | --- |
| Linux systems | Ubuntu, SSH keys, systemd, package/kernel updates, LVM/ext4, mount validation |
| Containers | Docker, Compose, image lifecycle, health checks, staged updates and rollback preservation |
| Automation | Ansible health/readiness checks, Python update metadata inspection, systemd job hooks, Bash/rsync |
| Storage and recovery | Independent photo/backup drives, PostgreSQL backup replication, isolated Immich restore, SHA-256 |
| Networking and monitoring | Tailscale, UFW, Pi-hole, Uptime Kuma, Portainer, service alerts |
| Technical operations | Read-only assessment, change preparation, incident write-ups, test evidence and project tracking |

## Current infrastructure

The operating Ubuntu server runs **nine production Docker containers** (Immich services, Pi-hole, Uptime Kuma, Portainer and OpenGym). Photo originals and the independent backup reside on separate physical HDDs. systemd schedules weekly full-library backups, daily PostgreSQL replication and patch-image preparation; Uptime Kuma receives maintenance heartbeats.

```text
Mac / Ansible controller ---- SSH / Tailscale ---- Ubuntu + Docker
                                                  |-- Immich + PostgreSQL + Valkey
                                                  |     |-- Primary photo HDD
                                                  |     '-- Independent backup HDD
                                                  |-- Pi-hole / Uptime Kuma / Portainer
                                                  |-- OpenGym API / Web
                                                  '-- systemd jobs -> Push notifications
```

[Current deployed architecture](architecture/current-homelab.md) · [Storage/backup workflow](automation/immich-backup.md)

**Distinct from production:** A Lenovo M720q boots TrueNAS SCALE and has an accessible management UI; its proposed DAS, ZFS pool and NAS shares are **not deployed**. The 18U rack, Jellyfin and AI workstation are future plans. [NAS research and verification](projects/lenovo-m720q-nas/README.md)

## Six featured technical projects

| Project | Problem → verified result |
| --- | --- |
| [Linux LVM storage expansion](maintenance/lvm-root-expansion-2026-12-01.md) | Root at **84%**; expanded existing LV online by **40 GiB**, bringing immediate usage to **48%** without losing Docker rollback images |
| [Isolated Immich disaster recovery](troubleshooting/immich-disaster-recovery-2026-12-01.md) | Restored a PostgreSQL database and **10 original photos**, with **10/10** authenticated download checksums matching |
| [Ansible health checks V1–V3](automation/ansible-health-check-v3.md) | Resolved sudo-rs escalation issues and executed **19 read-only tasks**; separate readiness assessment correctly reported **ATTENTION** |
| [Docker image update detection](troubleshooting/docker-containerd-image-digest-comparison.md) | Corrected false AVAILABLE results using OCI configuration/layer comparisons; differentiated **AVAILABLE, STAGED and OK** |
| [Weekly backups and 30-day retention](automation/immich-backup.md) | Verified retained-photo recovery and **actual scheduled expiration** of an aged directory while preserving newer ones |
| [Maintenance success/failure alerts](automation/immich-maintenance-notifications.md) | Controlled DOWN/UP alert tests and genuine backup/DB heartbeats; patch notification still awaiting scheduled verification |

[Read all six as technical case studies, with decisions, limitations and review questions](docs/TECHNICAL-CASE-STUDIES.md).

## Automation source code

**Project #60 completed December 11, 2026.** The six user-approved sanitized files have been published and independently fetched from GitHub. **All six published Git blob hashes match the original ZIP archive exactly.** No substitute code was invented.

| Source file | Purpose |
| --- | --- |
| [Automation README](automation/README.md) | Architecture, setup, safeguards and validation boundaries |
| [Ansible playbook](automation/ansible/homelab-health-check.yml) | Health dashboard and expanded readiness orchestration |
| [Example inventory](automation/ansible/inventory.example.ini) | Reserved documentation-only address |
| [Docker update checker](automation/python/docker-update-check.py) | Registry/OCI comparison and GHCR reliability logic |
| [Readiness checker](automation/python/homelab-readiness.py) | Docker, storage, backup, timer, Uptime Kuma and readiness assessment |
| [.gitignore](automation/.gitignore) | Excludes local inventory, secrets, database copies and caches |

Both Python files passed syntax parsing, the playbook's YAML structure and 19 tasks were verified, and imports and relative helper paths were checked. The uploaded files were reviewed for obvious secrets and personal infrastructure information. This is **not** a comprehensive security audit or production execution test of the sanitized copies. See the [automation README](automation/README.md) for operating restrictions.

## Operational approach and selected investigations

My change workflow is **inspect → isolate the fault → validate prerequisites → make the smallest approved change → test → document what remains unverified**. Backups, rollback images and source configuration are preserved where feasible. A clean Ansible recap is not treated as a guarantee that an application or remote access works.

- [Patch updater failure caused by missing systemd backup timestamp](troubleshooting/immich-patch-backup-timestamp-2026-12-02.md) — repaired recording, preserved fail-closed behavior; scheduled patch verification still pending.
- [Docker/containerd digest comparison](troubleshooting/docker-containerd-image-digest-comparison.md) — identified mismatched local/registry identifiers.
- [Ansible V3 sudo-rs prompt compatibility](automation/ansible-health-check-v3.md) — preserved interactive authorization; documented the tradeoff of longer sudo caching.
- [Read-only security review](security/audit-2026-11-10.md) — SSH/UFW/container configuration checks with explicitly limited conclusions.

## December 9, 2026 — 50% milestone

**30 of 60 roadmap projects were verified completed at the earlier 50.0% checkpoint, with no additional hardware spending; the later evening milestone is 31/60 (51.7%)**. The [master tracker](docs/PROJECT-STATUS.md) was reconciled separately by the Roadmap chat; this README summarizes its documented milestones.

- **Safety under failure:** [10/10 Docker registry simulations](troubleshooting/docker-registry-failure-testing-2026-12-08.md) and [17/17 backup failure tests](automation/immich-backup-failure-tests-2026-12-08.md) passed. Tests were isolated, not production network or drive outages.
- **Scheduled automation:** [Screenshot Review](automation/screenshot-review-verification-2026-12-08.md) passed 11/11 isolated tests and demonstrated successful scheduled album synchronization without duplicate entries.
- **Networking:** [Network Watchdog V2.1](troubleshooting/network-watchdog-v21-2026-12-08.md) fixed a real systemd environment error (missing `HOME`), then passed targeted tests and actual five-minute scheduled checks. No automatic network restarts enabled.
- **Immich maintenance:** [Scheduled patch preparation](automation/immich-patch-preparation.md) ran successfully on December 9 with **no eligible patch, download or deployment**; [all three maintenance Push heartbeat types](automation/immich-maintenance-notifications.md) were verified.
- **External library:** [Read-only investigation](troubleshooting/immich-external-library-reindexing.md) verified 4,052 indexed external assets and disabled automated scanning/watch behavior for the investigated setup. No claim of permanent prevention.
- **Still pending:** [Burst Review V2](automation/immich-burst-review.md) passed 39 isolated tests and a controlled six-photo addition, but its **first December 10 nightly execution** has not yet been verified. Project #60 source is now published and independently verified; [Docker security hardening](security/audit-2026-11-10.md) still requires planned in-person work.

**Engineering evidence:** 94 isolated tests passed across registry (10), backup (17), screenshot (11), watchdog V2 (17) and Burst V2 (39). Not all 94 tests were production execution tests.

## December 9 Evening — Security Hardening and 51.7% Completion

The Roadmap Chat verified **31 of 60 projects completed (51.7%)** after scoped [Docker and Portainer hardening](security/docker-security-hardening-2026-12-09.md) passed **10/10 gates**. Portainer CE **2.45.5** is pinned to an exact image digest, unused port **8000** is no longer published, and HTTPS management on **9443** was verified. Firewall persistence, protected rollback resources, access and nine running containers were checked. **Eight Uptime Kuma monitors were UP** at the evening verification. Residual socket, TLS trust and off-LAN access risks remain documented.

[Ubuntu maintenance follow-up](maintenance/ubuntu-docker-maintenance-2026-12-07.md) records the later approved security update and controlled reboot. **Project #50:** a 90-day retention *target* has been approved for testing, but production stays at **30 days**. **Project #51:** daily copy-only photo backup is assessment-only and not installed. Both are paused. **Project #11:** Burst Review V2 is still awaiting its genuine December 10 02:50 PST scheduled check. **Project #60:** approved sanitized code is not yet published.

This milestone used **$0 additional hardware spending**; hardware purchases remain on hold.

## Status, roadmap and contact

[**Project Status & Roadmap**](docs/PROJECT-STATUS.md) is the single project register. It distinguishes completed implementations from pending verification, research and hardware holds. The December 9 **evening post-reboot** handoff reported nine running production containers, eight Uptime Kuma monitors UP, 19 Ansible tasks passed, no failed systemd services, no remaining APT updates and no new reboot requirement. Earlier morning pending-update/reboot findings remain valid as historical observations. This is **dated evidence**, not live monitoring or a fresh READY classification.

**Career focus:** Help Desk, IT Support, IT Operations and Junior Linux Administration.  
**LinkedIn:** [Thai Tran](https://www.linkedin.com/in/thai-tran-a00534214/)

[Full prior README and historical milestone narrative](docs/README-ARCHIVE-2026-12-08.md)

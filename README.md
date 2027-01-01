# Johnny's Homelab

**Personal Linux infrastructure lab | IT support • IT operations • Junior systems administration**

I'm developing practical IT skills by operating and troubleshooting a self-hosted Ubuntu server. This repository documents what I configured, what failed, how I investigated it, and the evidence I used to verify fixes. It is a **personal homelab**, not a claim of enterprise employment or enterprise-grade reliability.

**Start here:** [Software roadmap (38/53 — 71.7%)](docs/SOFTWARE-ROADMAP.md) · [Hardware roadmap](docs/HARDWARE-ROADMAP.md) · [Master project register](docs/PROJECT-STATUS.md) · [Technical case studies](docs/TECHNICAL-CASE-STUDIES.md) · [Current architecture](architecture/current-homelab.md)

**Verified evidence:** [December 11 sanitized portfolio evidence](docs/portfolio-evidence-2026-12-11.md) — representative recovery, Ansible health checks and Docker registry troubleshooting.

## Software portfolio progress — Phase 1 + Phase 2

**Primary metric: 38/53 completed software projects — 71.7%.** The software roadmap is intentionally separate from **24 unfinished hardware-dependent projects**.

**Software progress:** 🟩🟩🟩🟩🟩🟩🟩🟨🟨🟨 **38/53 (71.7%)** — green = verified completed, yellow = planned remaining (ten-segment visualization is rounded).

| Phase | Verified completed | Total | Status |
| --- | ---: | ---: | --- |
| **Phase 1 — Production Infrastructure** | **36** | **36** | **100%** 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 |
| **Phase 2 — Advanced Software & IT Operations** | **2** | **17** | **11.8%** 🟩🟨🟨🟨🟨🟨🟨🟨🟨🟨 |

**Phase 2 is underway; #61 and #76 are operationally verified complete.** The 17 Phase 2 projects (#61–77) expand the lab toward SMART disk monitoring, configuration/data backups, automated CI tests, centralized logging, full recovery, external firewall validation, vulnerability scanning, advanced Ansible management, independent monitoring, performance analysis, IAM, service desk, TLS administration, and in-development checksum-based Immich re-upload protection.

**Approved initial Build order:** #61 SMART monitoring → #62 configuration backups → #64 GitHub Actions/automated testing → #63 non-Immich backup coverage. #61 completed December 14; #62 is deployed, pending scheduled and final recovery verification; #64 and #63 remain Planned.

**Documentation:** [Software Phase 1/2 roadmap](docs/SOFTWARE-ROADMAP.md) · [Separate hardware roadmap](docs/HARDWARE-ROADMAP.md) · [Canonical master register with completion gates](docs/PROJECT-STATUS.md).

**Historical milestone, December 13, 2026:** **36/60 (60.0%)** under the prior combined project register, completed with **$0 additional hardware spending**. That dated achievement is preserved; **38/53 (71.7%) is the current primary software progress indicator**.

**December 14 — SMART monitoring (#61):** First genuine 30-minute scheduled check and heartbeat verified at 21:30:02 PST; controlled DOWN/UP tests and phone alerts passed. Boot SSD and photo HDD PASS; aging USB backup HDD CAUTION (20 previously known reallocated sectors). Nine of nine monitors UP and zero failed systemd units at the dated verification. Disk monitoring does not guarantee reliability. [Full SMART monitoring case study](automation/smart-disk-monitoring.md) · [Project #61 verification](docs/PROJECT-STATUS.md#61-smart-disk-monitoring-and-alerts).

**December 19 — Daily health report (#76):** Genuine scheduled execution at 19:00 Pacific completed at 19:00:22; 19/19 Ansible tasks, zero changes/failures, notification delivered first attempt, nine containers and ten monitors UP, overall CAUTION due to existing backup HDD SMART warning. Operational completion recorded; [full case study](automation/daily-homelab-health-report.md) and [project verification](docs/PROJECT-STATUS.md#76-automated-daily-homelab-health-report).

**December 19 maintenance:** Immich Server/ML v4.0.0 and Netdata 2.13.1 verified after controlled upgrade; PostgreSQL 14.19 and Valkey 9 unchanged. Post-v4 automation validation and PostgreSQL migration remain outstanding. [Maintenance and verification queue](docs/PROJECT-STATUS.md#december-19-maintenance-and-operational-follow-ups).

## Hardware roadmap — separately tracked

**24 existing unfinished hardware-dependent projects (#26–49):** 3 In Progress (planning/design), 7 Planned, 10 Research and 4 Blocked / On Hold. **Hardware purchasing remains on hold.** Dedicated NAS expansion, the 18U rack, additional mini PCs, Jellyfin compute, an RTX 3090 workstation and switching/rack equipment remain unpurchased or unbuilt plans where indicated in the tracker. These 24 projects do not contribute to the 53-project software denominator. [Hardware project dashboard](docs/HARDWARE-ROADMAP.md).

## Historical December 13, 2026 — 60% milestone and backup engineering

**At the original December 13 checkpoint, 36/60 projects (60.0%) were completed**, including all 36 software-first Phase 1 workstreams, with **$0 additional hardware purchases**. The then-remaining 24 hardware-dependent projects were held for future phases. Phase 2 approval established a software-only denominator of 51, with a starting baseline of 36/51 (70.6%); see the dashboards above for current progress.

The deployed [backup architecture](docs/backup-architecture-2026-12-13.md) now combines **Sunday 03:00 Pacific full-library rsync**, **Monday–Saturday 05:00 copy-only media protection**, independent native PostgreSQL backup replication, a persistent successful-backup completion timestamp, and systemd/Uptime Kuma maintenance notifications. Isolated backup failure-path tests previously passed **17/17**.

**#50 — 90-day retention completed December 13:** implemented December 11, verified during the December 13 genuine weekly run (**03:00:02–03:32:54 PST**), with active `-mtime +90`; November 8 and November 10 folders preserved and December 13 folder created. **Actual automatic expiration after more than 90 days is still unobserved**. December 6's successful 30-day expiration remains a historical milestone.

**#51 — daily copy-only completed December 12:** implemented December 11. The real 05:00 scheduled **apply-mode** run completed at **05:02:35 PST**, with zero deleted files across **three configured media directories**. Earlier controlled copy tests passed. It is complementary to weekly full sync and database replication, **not proof of complete backup coverage outside the configured paths**.

**December 13 operating evidence:** Four Immich containers healthy; photo/backup drives **35% / 12%** used; DB archive, full-photo backup, and completion recorder verified. **One unrelated failed systemd unit, `fwupd-refresh.service`, is awaiting investigation**. These readings are historical, not live monitoring.

**Additional investigations:** December 12 iPhone Immich upload interruption resolved by reconnecting Tailscale; all **915 selected assets** backed up with zero remaining. A December 11 local firewall configuration audit passed, but independent external-exposure testing remains outstanding.

## December 17, 2026 — GPU timeout investigation and controlled driver migration

**Status: Immediate remediation verified December 17; approximately 48-hour stability observation reported December 19.** Investigation identified **158,647 matching Nouveau GPU-related kernel log entries** (not 158,647 independently confirmed failures), beginning at 02:36 PST, with repeated `tu102_vmm_flush` warnings. Separate power-button evidence and household confirmation established a manual shutdown; the cause of the GPU timeouts, fan noise, and possible hardware issues remains unproven.

After comparing package plans, the GTX 1650 was migrated from Nouveau to **NVIDIA 620.73.04** with precompiled kernel modules instead of DKMS (**27 rather than 59 new packages** in the compared plans). A **67 MB protected rollback backup** passed six integrity checks, and a controlled reboot succeeded. Immediate checks reported **0 matching post-migration GPU errors**, **27.19°C**, **35% reported fan speed**, **7.50 W**, **9/9 Docker containers running**, **9/9 Uptime Kuma monitors UP**, **0 failed systemd units**, **2/2 storage mounts**, and **19 successful Ansible V3 tasks**; real DOWN/UP alert delivery was verified. These are **dated post-change observations**, not proof of 48-hour stability.

**December 19 follow-up:** Build reports approximately 48 hours without recurring matching GPU errors, five-minute GPU monitoring and controlled DOWN/recovery alerts and scheduled execution verified. Definitive root cause and comprehensive hardware stress validation remain unproven; classified under existing maintenance and monitoring workstreams, no new project credit.

[Full incident investigation and remediation report](troubleshooting/nouveau-gpu-timeout-2026-12-17.md) · [Technical case-study summary](docs/TECHNICAL-CASE-STUDIES.md).

## December 19, 2026 — Unattended operations, encrypted backups and Immich v4

**#76 daily health reporting — operationally completed.** The first **genuine 7:00 PM Pacific** unattended Ubuntu-local run completed at **7:00:22 PM** (21.718 seconds), with **19/19 Ansible tasks**, zero changes/failures, a successful first-attempt phone notification, **9/9 running containers** and **10/10 monitors UP**. Its overall **CAUTION** reflects the already-known USB backup HDD SMART warning rather than a job failure. The original MacBook-run playbook is preserved. **90-day log retention and a 512 MiB limit are configured**, but actual 90-day expiration has not yet been observed. [Read the daily health-report case study](automation/daily-homelab-health-report.md).

**#62 encrypted configuration backups — deployed, Pending Verification.** Public-key GPG encryption, separated private-key recovery, SHA-256 checks, SSD-to-HDD encrypted archive replication and protected daily 8 PM scheduling are deployed. Prototype recovery and controlled safety tests passed. **The first genuine 8 PM scheduled run, matching final SSD/HDD archives, full final MacBook recovery, Immich v4 manifest coverage and selected failure/boundary checks remained open at the 7:21 PM reporting checkpoint.** Do not count #62 as Completed. [Read the configuration-backup engineering case study](automation/encrypted-configuration-backups.md).

**Immich v4 controlled migration — initial verification passed.** Immich Server and Machine Learning advanced from **v3.4.2 to v4.0.0**, while PostgreSQL **14.19** and Valkey **9** remained pinned. Safeguards included logical/cold PostgreSQL backups, encrypted configuration and preserved images/recovery points. Four Immich containers were healthy, the API identified v4.0.0, and planned downtime ended in HTTP 200 recovery. **Post-v4 scheduled job compatibility, machine learning validation and deferred PostgreSQL migration remain open.** [Read the December 19 migration report](maintenance/immich-v4-upgrade-2026-12-19.md).

**NVIDIA incident follow-up:** Approximately **48 hours without matching recurring GPU errors** were observed after migration to driver **620.73.04**. **Five-minute GPU monitoring** and Uptime Kuma Push alerts were implemented, with controlled DOWN/recovery tests and recurring execution confirmed. This is **not** proof of hardware health or indefinite driver stability; no separate project completion credit was added. [Read the updated GPU incident report](troubleshooting/nouveau-gpu-timeout-2026-12-17.md).

**At the December 19 checkpoint, master progress was 38/52 software projects — 73.1%**, including Phase 1 **36/36** and Phase 2 **2/16**. Hardware remains a separate 24-project inventory.

**December 21 — Planned re-upload protection (#77):** Two controlled experiments reproduced deleted assets returning with new IDs and identical checksums. [Immich Re-upload Guard](docs/PROJECT-STATUS.md#77-immich-re-upload-guard) began local, API-free Python prototype development January 1, 2027 (earlier than the original January 4 target); no production deployment or completion credit. Current software progress **38/53 (71.7%)**, Phase 2 **2/17**.

## December 20–22 — Open-source development research and maintenance

**Immich Re-upload Guard (#77) — local prototype started January 1; not deployed.** Two controlled tests (HEIC and PNG, December 20–21) showed that an intentionally permanently deleted asset could return through mobile backup **under a new asset ID with the same content checksum**, while archived controls retained their asset IDs. The objective is reversible, account-safe exclusion that **keeps originals on the iPhone** and still backs up legitimate new assets. The proposed integration is **not yet validated**; first recheck upstream changes before attempting an independent tool. Original feasibility target: **January 4, 2027**; local development actually began **January 1, 2027**. [Read the controlled-test and upstream research report](docs/immich-reupload-guard-research.md).

**Three private Immich album automations remain operational:** Burst Review V2, Screenshot Review and TikTok Review. Their **December 21 snapshot** contained **659 album entries**: 93 burst, 435 screenshots, 131 TikTok; 658 on the timeline, one archived and none trashed. Packaging them for community use would require source sanitization, safe configuration, tests, compatible Immich versions, licensing and external validation. **No standalone public release has been made.** [Read the publication-readiness assessment](automation/album-automations-publication-readiness.md).

**Open Source Research & Development:** A dedicated discovery workflow and Monday project scouting look for unmet needs across Immich and other Linux/self-hosted software. Findings are candidates, **not automatically approved projects or published contributions**. [Read the R&D program](docs/OPEN-SOURCE-RESEARCH-DEVELOPMENT.md).

**December 21 maintenance:** Five Ubuntu APT updates installed, Immich advanced **v4.0.0 → v4.0.1**, and Pi-hole Core/Web/FTL updated to **6.7 / 6.6.2 / 6.9.1**. The dated check reported **9 running containers**, **10/10 Uptime Kuma monitors UP**, **zero remaining APT or Docker updates**, **zero failed systemd units**, and successful configuration backup/health report. The USB backup HDD's **20 reallocated sectors** and approximately **70% root disk usage** remain monitoring concerns; independent external access verification is outstanding. [Read the maintenance record](maintenance/ubuntu-docker-maintenance-2026-12-21.md).

**Project accounting remains 38/53 — 71.7% software completed.** #77 was registered as Planned on December 21 and is In Progress as of January 1. No new project ID, completed item, licensing decision, production deployment or public repository was created by this documentation.

## December 22–29, 2026 — Controlled upgrades, backup investigation and Immich research

**Immich Re-upload Guard (#77) was Planned at the December 29 checkpoint; now In Progress as of January 1.** Six read-only research observations compared the **December 18 baseline of 511 album entries** (93 Burst, 418 Screenshot) against current album membership and original checksums. On **December 29**, Burst **101**, Screenshot **468**, TikTok **152** totaled **721 album memberships**; **511 current entries matched baseline checksums under different asset IDs**. That count **does not yet prove one-to-one replacement of all 511 originals**. Additional uniqueness, duplicate-match and original-ID checks are still required. The original development target was **January 4, 2027 at 7 PM PST**; local development began **January 1** instead. No release date is committed. [Investigation and six-date data](docs/immich-reupload-guard-research.md).

**December 27 weekly Immich backup:** Successful **03:00–03:31:57** scheduled run included an intentional Immich stop/start for final consistency. Uptime Kuma recorded an approximately **60-second timeout** and eventual recovery. The monitoring recovery timestamp precedes the recorded container restart, so **exact application downtime remains uncertain**; there was no documented OOM kill or required firewall change. [Backup incident investigation](troubleshooting/immich-backup-timeout-2026-12-27.md).

**December 29 controlled maintenance:** 27 APT updates addressed; active Ubuntu kernel upgraded **7.0.0-48 → 7.0.0-56**, NVIDIA **620.73.04 → 620.85.02**, with older kernels and rollback assets retained. A temporary **hostname-specific IPv4 registry-download override**, subsequently removed, allowed the OpenGym web/API image update after intermittent GHCR IPv6 resets. The web and API containers were healthy and returned HTTP 200; **manual verification of existing OpenGym user data remains open**. [Maintenance report](maintenance/ubuntu-docker-maintenance-2026-12-29.md) · [GHCR incident](troubleshooting/ghcr-ipv6-download-failure-2026-12-29.md).

**Dated final health check:** **9/9 Docker containers running, 10/10 Uptime Kuma UP, zero pending APT/Docker updates, zero failed systemd units, Immich API and GPU functional**. Root SSD **71% used (27 GiB free)**; photo HDD **35% (573 GiB free)**; backup HDD **13% (762 GiB free)**. The backup HDD retains a **SMART caution: 20 unchanged reallocated sectors**. Manual configuration-backup and health-report services exited successfully at **20:05:19** and **20:05:37 PST**; **fresh ntfy phone delivery was not independently reverified**.

**Administrative software progress remains 38/53 — 71.7%**. No new project completion credit, hardware purchase, new repository or public release is claimed from this documentation.

## January 1, 2027 — Independent Python development begins

**Immich Re-upload Protection (Roadmap #77): In Progress — Local Prototype V0.1 created three days ahead of the January 4 target.** A separate **unpublished local Git repository** now contains five reusable checksum-history functions, JSON persistence and synthetic-data unit tests. The developer reported **5/5 test functions and 10/10 assertions passing**, four local Git commits and a clean working tree after a **3-hour, 6-minute** development session (11:46 AM–2:52 PM PST).

**Research closeout (January 1):** Burst Review **101**, Screenshot Review **474**, TikTok Review **158** = **733 album memberships**. December 18 Burst/Screenshot baseline **511**; **511 matching current records** with old checksums and new asset IDs were reported. **Full one-to-one proof of original replacement remains limited by the existing comparison method.**

**This is development progress, not a functional Immich upload blocker:** no live API connection, production media tests, file deletion, production deployment, released source or public independent repository. The ~**28% engineering estimate is subjective** and **not** the official roadmap completion metric.

[Read Development Day 1 journal](docs/development/immich-reupload-day-01.md) · [Research methodology](docs/immich-reupload-guard-research.md) · [Master project #77](docs/PROJECT-STATUS.md#77-immich-re-upload-guard).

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

The operating Ubuntu server runs **nine production Docker containers** (Immich services, Pi-hole, Uptime Kuma, Portainer and OpenGym). Photo originals and the independent backup reside on separate HDDs. systemd schedules Sunday full-library backups, Monday–Saturday daily copy-only media protection, independent daily PostgreSQL replication and patch-image preparation; Uptime Kuma receives maintenance heartbeats.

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
| [Weekly + daily backups and 90-day retention](docs/backup-architecture-2026-12-13.md) | Real scheduled weekly/daily runs verified; 90-day policy confirmed; actual >90-day expiration remains unobserved |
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

## Historical milestone — December 9, 2026 (50%)

**30 of 60 roadmap projects were verified completed at the earlier 50.0% checkpoint, with no additional hardware spending; the later evening milestone is 31/60 (51.7%)**. The [master tracker](docs/PROJECT-STATUS.md) was reconciled separately by the Roadmap chat; this README summarizes its documented milestones.

- **Safety under failure:** [10/10 Docker registry simulations](troubleshooting/docker-registry-failure-testing-2026-12-08.md) and [17/17 backup failure tests](automation/immich-backup-failure-tests-2026-12-08.md) passed. Tests were isolated, not production network or drive outages.
- **Scheduled automation:** [Screenshot Review](automation/screenshot-review-verification-2026-12-08.md) passed 11/11 isolated tests and demonstrated successful scheduled album synchronization without duplicate entries.
- **Networking:** [Network Watchdog V2.1](troubleshooting/network-watchdog-v21-2026-12-08.md) fixed a real systemd environment error (missing `HOME`), then passed targeted tests and actual five-minute scheduled checks. No automatic network restarts enabled.
- **Immich maintenance:** [Scheduled patch preparation](automation/immich-patch-preparation.md) ran successfully on December 9 with **no eligible patch, download or deployment**; [all three maintenance Push heartbeat types](automation/immich-maintenance-notifications.md) were verified.
- **External library:** [Read-only investigation](troubleshooting/immich-external-library-reindexing.md) verified 4,052 indexed external assets and disabled automated scanning/watch behavior for the investigated setup. No claim of permanent prevention.
- **At this December 9 checkpoint:** Burst Review V2 still awaited scheduled verification; #60 source publication and #22 scoped Docker hardening subsequently completed. See [master roadmap](docs/PROJECT-STATUS.md) for current statuses.

**Engineering evidence:** 94 isolated tests passed across registry (10), backup (17), screenshot (11), watchdog V2 (17) and Burst V2 (39). Not all 94 tests were production execution tests.

## Historical milestone — December 9 evening (51.7%)

The Roadmap Chat verified **31 of 60 projects completed (51.7%)** after scoped [Docker and Portainer hardening](security/docker-security-hardening-2026-12-09.md) passed **10/10 gates**. Portainer CE **2.45.5** is pinned to an exact image digest, unused port **8000** is no longer published, and HTTPS management on **9443** was verified. Firewall persistence, protected rollback resources, access and nine running containers were checked. **Eight Uptime Kuma monitors were UP** at the evening verification. Residual socket, TLS trust and off-LAN access risks remain documented.

[Ubuntu maintenance follow-up](maintenance/ubuntu-docker-maintenance-2026-12-07.md) records the later approved security update and controlled reboot. **As of December 9 only:** Retention expansion and daily copy-only backup had not been deployed; both are now verified as completed December 12–13 (see current section above). **As of December 9 only:** Burst Review V2 awaited its first scheduled run and #60 source publication was not yet complete; the current master tracker records both as completed.

This milestone used **$0 additional hardware spending**; hardware purchases remain on hold.

## Status, roadmap and contact

[**Project Status & Roadmap**](docs/PROJECT-STATUS.md) is the single project register. It distinguishes completed implementations from pending verification, research and hardware holds. The historical December 9 **evening post-reboot** handoff reported nine running production containers, eight Uptime Kuma monitors UP, 19 Ansible tasks passed, no failed systemd services, no remaining APT updates and no new reboot requirement. Earlier morning pending-update/reboot findings remain valid as historical observations. This is **dated evidence**, not live monitoring or a fresh READY classification.

**Career focus:** Help Desk, IT Support, IT Operations and Junior Linux Administration.  
**LinkedIn:** [Thai Tran](https://www.linkedin.com/in/thai-tran-a00534214/)

[Full prior README and historical milestone narrative](docs/README-ARCHIVE-2026-12-08.md)

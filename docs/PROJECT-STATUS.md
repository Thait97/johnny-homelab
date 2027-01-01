# Johnny's Homelab — Project Status & Roadmap

**Last updated:** January 1, 2027 (#77 local Prototype V0.1 reconciled to In Progress; software 38/53 — 71.7%)
**Repository:** [Thait97/johnny-homelab](https://github.com/Thait97/johnny-homelab)  
**Purpose:** Single authoritative register for software and hardware project IDs, statuses, evidence, dependencies and acceptance criteria. [Software dashboard](SOFTWARE-ROADMAP.md) · [Hardware dashboard](HARDWARE-ROADMAP.md).

> **Evidence boundary:** Statuses reflect repository documentation and supplied build handoffs, not live inspection of the Ubuntu server, Mac or NAS. **Last verified** means the last dated evidence in the documentation, not the date this page was written. When a design was only discussed, the entry says **Not verified**. Unproven CAD, purchases and scheduled jobs are not marked complete.

## December 22–29 operational handoff — documentation-only reconciliation

The December 29 Build handoff adds **six read-only Immich re-upload observations**, a December 27 successful weekly backup with deliberate Immich stop/start and a roughly one-minute monitoring timeout, and December 29 Ubuntu/NVIDIA/OpenGym maintenance. The checksum comparison reported **511 matching current album entries** but does **not** yet prove one-to-one replacement of all baseline originals. At that December 29 checkpoint, development of #77 was **Planned** for January 4, 2027; actual local development began January 1.

**Verified December 29 maintenance snapshot:** kernel 7.0.0-56, NVIDIA 620.85.02, nine containers running, ten monitors UP, zero failed systemd units, root SSD 71% used, and backup HDD SMART caution with 20 stable reallocated sectors. Manual configuration backup and health-report jobs succeeded; renewed ntfy delivery and OpenGym user-data verification remain outstanding.

[Immich re-upload longitudinal research](immich-reupload-guard-research.md) · [December 27 backup timing investigation](../troubleshooting/immich-backup-timeout-2026-12-27.md) · [December 29 maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-29.md) · [GHCR incident](../troubleshooting/ghcr-ipv6-download-failure-2026-12-29.md).

**Project statuses and original milestone dates are unchanged by this documentation-only handoff.** All Phase 2 implementation credit remains governed by verified completion gates, not incident write-ups.

## Portfolio progress at a glance

### Primary: Software roadmap — Phase 1 + Phase 2

| Metric | Count |
| --- | ---: |
| **Completed software projects** | **38** |
| Registered Phase 2 software projects | 17 |
| **Total software projects** | **53** |
| **Remaining software projects** | **15** |
| **Software completion** | **38/53 — 71.7%** |

**Software progress (verified completion vs remaining):** 🟩🟩🟩🟩🟩🟩🟩🟨🟨🟨 **38/53 — 71.7%**. Green = verified completed; yellow = remaining, with blocks rounded for display. The numeric fraction is authoritative.

| Phase | Completed | Total | Progress |
| --- | ---: | ---: | --- |
| **Phase 1 — Production Infrastructure** | **36** | **36** | **100%** 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 |
| **Phase 2 — Advanced Software & IT Operations** | **2** | **17** | **11.8%** 🟩🟨🟨🟨🟨🟨🟨🟨🟨🟨 |

**Software goal:** **53/53 (100%)**, subject to actual project completion evidence. Phase 2 has two verified completions; remaining planned or in-progress work is not verified deployed experience. [Software-only roadmap](SOFTWARE-ROADMAP.md).

### Separate: Hardware and hardware-dependent roadmap

**24 remaining hardware-dependent projects (existing IDs #26–49)** — 3 In Progress (planning/design), 7 Planned, 10 Research, 4 Blocked / On Hold. **Purchases remain on hold; $0 additional hardware spending for the December 13 software milestone.** Hardware projects are excluded from the software progress denominator. [Hardware roadmap](HARDWARE-ROADMAP.md).

### Combined administrative inventory (not the primary progress metric)

| Status | Count |
| --- | ---: |
| **Total registered projects** | **77** |
| Completed | 38 |
| In Progress | 4 |
| Pending Verification | 1 |
| Planned | 20 |
| Research | 10 |
| Blocked / On Hold | 4 |

Counts derive from the 77 unique entries below: **53 software projects (38 completed, 1 in progress, 13 planned, 1 pending verification)** plus **24 unfinished hardware-dependent projects**. No combined completion percentage is used as the primary milestone.

**Historical checkpoint:** **36/60 — 60.0%**, achieved **December 13, 2026**, before Phase 2 expansion. This is preserved as an authentic dated milestone, not the current denominator.

## Status definitions

- **Completed:** Implemented, tested and verified for the defined scope; ordinary maintenance can continue.
- **In Progress:** Being built, configured, refined or investigated with work underway.
- **Pending Verification:** Implemented or mitigated, but an important test or operational observation remains missing.
- **Planned:** Direction accepted, implementation not started.
- **Research:** Alternatives, measurements or feasibility still under evaluation.
- **Blocked / On Hold:** Awaiting design decision, dependencies, funding or hardware; no implied purchase approval.

**Priorities:** Critical = protect irreplaceable data; High = security/reliability blockers or important dependencies; Medium = useful next build; Low = optional/capability later.

## Master project dashboard

**Authoritative register:** All original 60 records remain intact below; Phase 2 entries #61–77 are appended at the end of the table. [Software-only summary](SOFTWARE-ROADMAP.md) · [Hardware-only summary](HARDWARE-ROADMAP.md).

| Project | Status | Priority | Last verified | Next action |
| --- | --- | --- | --- | --- |
| [Ubuntu maintenance & controlled reboot](#ubuntu-maintenance-controlled-reboot) | Completed | Routine | 2026-12-09 | Routine maintenance; recheck updates and health periodically. |
| [Ubuntu unattended security patching](#ubuntu-unattended-security-patching) | Completed | High | 2026-11-13 | Review latest unattended-upgrades logs |
| [Docker & Compose production infrastructure](#docker-compose-production-infrastructure) | Completed | High | 2026-12-07 | Maintain nine-container monitoring and preserve OpenGym rollback images after verified update |
| [Immich photo-management service](#immich-photo-management-service) | Completed | Critical | 2026-12-19 | Verify post-v4 scheduled automation compatibility; preserve recovery points. |
| [Immich full-library weekly backup](#immich-full-library-weekly-backup) | Completed | Critical | 2026-12-13 | Continue weekly backup and completion-recorder monitoring |
| [Daily PostgreSQL backup replication](#daily-postgresql-backup-replication) | Completed | Critical | 2026-12-07 | Check a future scheduled archive-integrity result and genuine heartbeat |
| [Immich patch-only image preparation](#immich-patch-only-image-preparation) | Completed | High | 2026-12-09 | Continue scheduled patch-only checks; no automatic deployment. |
| [Immich 30-day retention expiration verification](#immich-30-day-retention-expiration-verification) | Completed | High | 2026-12-07 | Historical 30-day milestone; monitor current 90-day policy under #50 |
| [Immich full disaster-recovery restore](#immich-full-disaster-recovery-restore) | Completed | Critical | 2026-12-01 | Plan separate full-library/video and second independent recovery exercises; original representative recovery criterion is met |
| [Immich backup failure-path hardening](#immich-backup-failure-path-hardening) | Completed | High | 2026-12-08 | Review optional source UUID hardening separately |
| [Immich external-library re-index investigation](#immich-external-library-re-index-investigation) | Completed | High | 2026-12-09 | Continue read-only observation of external-library behavior |
| [Burst Review automation](#burst-review-automation) | Completed | Medium | 2026-12-11 | Continue routine nightly monitoring |
| [Screenshot Review automation](#screenshot-review-automation) | Completed | Medium | 2026-12-08 | Reverify after relevant Immich schema upgrades |
| [Network watchdog](#network-watchdog) | Completed | Medium | 2026-12-09 | Continue five-minute monitoring and review transition logs |
| [Uptime Kuma monitoring and alerts](#uptime-kuma-monitoring-and-alerts) | Completed | High | 2026-12-02 | Continue periodic monitor and alert tests; track maintenance heartbeats in #15 |
| [Backup/patch failure notifications](#backuppatch-failure-notifications) | Completed | High | 2026-12-09 | Continue monitoring genuine job heartbeats. |
| [Pi-hole DNS and network infrastructure](#pi-hole-dns-and-network-infrastructure) | Completed | High | 2026-12-01 | Confirm selected clients still use correct Pi-hole filtering |
| [Tailscale and SSH remote access](#tailscale-and-ssh-remote-access) | Completed | High | 2026-12-09 | Repeat off-LAN SSH after reboot. |
| [Ansible health-check playbook](#ansible-health-check-playbook) | Completed | High | 2026-12-01 | Run again after next maintenance to confirm clean read-only reporting |
| [Travel Check Checklist](#travel-check-checklist) | Completed | High | 2026-11-29 | Use checklist on next actual departure and note exceptions |
| [Expanded Ansible travel readiness](#expanded-ansible-travel-readiness) | Completed | High | 2026-12-09 | Repeat independent off-LAN verification after reboot. |
| [Root disk capacity monitoring](#root-disk-capacity-monitoring) | Completed | High | 2026-12-01 | Continue routine disk capacity monitoring; keep rollback images until app functionality verification |
| [Docker security hardening follow-up](#docker-security-hardening-follow-up) | Completed | High | 2026-12-09 | Review residual socket and TLS risks separately. |
| [Docker network/firewall persistence](#docker-networkfirewall-persistence) | Completed | High | 2026-11-10 | Recheck IPv4/IPv6 DOCKER-USER rules after next Docker update |
| [Mac Docker/Homelable standalone install](#mac-dockerhomelable-standalone-install) | Completed | Medium | 2026-11-10 | Open localhost UI on Mac before designing rack |
| [Lenovo M720q TrueNAS controller](#lenovo-m720q-truenas-controller) | Completed | High | 2026-11-06 | Recheck boot and LAN management before new expansion tests |
| [NAS storage expansion integration](#nas-storage-expansion-integration) | Blocked / On Hold | High | 2026-11-06 | Measure boot-SSD carrier vs PCIe riser/HBA clearance before purchases |
| [3D-printed six-bay NAS enclosure](#3d-printed-six-bay-nas-enclosure) | Research | High | Not verified | Select exact six-bay CAD design and inspect its M720q mounting dimensions |
| [Fusion 360 CAD six-bay model](#fusion-360-cad-six-bay-model) | Research | Medium | Not verified | Locate project-owned Fusion 360 file and confirm it exists and opens |
| [Custom 19-inch 2U NAS rack mount](#custom-19-inch-2u-nas-rack-mount) | Research | Medium | Not verified | Check whether six-bay form factor can physically fit 2U and 19-inch rails |
| [HDD cooling/airflow](#hdd-coolingairflow) | Research | High | Not verified | Specify target 3.5-inch drive model and calculate cooling/air path |
| [External drive PSU and power safety](#external-drive-psu-and-power-safety) | Blocked / On Hold | High | Not verified | Create five/six-drive 12V/5V spin-up power budget and wiring diagram |
| [ASM1166 vs LSI HBA selection](#asm1166-vs-lsi-hba-selection) | Research | High | 2026-11-09 research | Compare M.2/PCIe ports, firmware, boot-drive fit and cooling on measured M720q |
| [SATA/SAS cable and drive power distribution](#satasas-cable-and-drive-power-distribution) | Research | High | Not verified | Diagram each connector from host to hot-swap bays and PSU |
| [ZFS pool design and disk tests](#zfs-pool-design-and-disk-tests) | Planned | High | Not verified | Compare RAIDZ2 vs mirrors and record capacity/failure tradeoffs |
| [NAS SMB/NFS shares](#nas-smbnfs-shares) | Planned | Medium | Not verified | Draft read/write permission and client access plan |
| [NAS backup and recovery design](#nas-backup-and-recovery-design) | Planned | High | Not verified | Define second-copy destination, retention and test-restore procedure |
| [18U 19-inch rack layout](#18u-19-inch-rack-layout) | In Progress | Medium | 2026-11-10 | Draft U-by-U layout with switch/patch panel/screen/shelf/UPS |
| [Homelable 18U rack visualization](#homelable-18u-rack-visualization) | In Progress | Medium | 2026-11-10 | Create first rack canvas, place current and future nodes, export PNG |
| [Onshape physical-fit modeling](#onshape-physical-fit-modeling) | In Progress | High | 2026-11-10 | Model M720q SSD/HBA/lid clearance using measured dimensions |
| [Rack patch panel and switch](#rack-patch-panel-and-switch) | Research | Medium | Not verified | Compare port counts and 2.5GbE uplinks with rack form factor |
| [2.5GbE NAS–compute networking](#25gbe-nascompute-networking) | Planned | Medium | Not verified | Define two-node throughput requirement and port/adaptor inventory |
| [Rack monitoring screen](#rack-monitoring-screen) | Planned | Low | Not verified | Set screen size/U placement and Pi/thin-client interface |
| [UPS and rack power management](#ups-and-rack-power-management) | Research | High | Not verified | Measure actual rack equipment wattage and define shutdown runtime target |
| [Jellyfin mini PC](#jellyfin-mini-pc) | Research | Medium | Not verified | Shortlist Intel Quick Sync mini PCs and verify codec/2.5GbE support |
| [Dedicated infrastructure mini PC](#dedicated-infrastructure-mini-pc) | Planned | Low | Not verified | Define services worth moving off Ubuntu and minimum hardware spec |
| [Raspberry Pi infrastructure roles](#raspberry-pi-infrastructure-roles) | Research | Low | Not verified | Choose Pi role only if it adds value beyond existing Pi-hole |
| [AI RTX 3090 workstation](#ai-rtx-3090-workstation) | Blocked / On Hold | Low | Not verified | Record power, cooling and 4U case budget before any purchase |
| [Centralized NAS/media architecture](#centralized-nasmedia-architecture) | Planned | Medium | 2026-11-06 design | Document which workloads keep local DB/metadata vs NAS originals |
| [Future Immich/Jellyfin service migration](#future-immichjellyfin-service-migration) | Blocked / On Hold | High | Not verified | Write non-destructive cutover/rollback checklist for photo and media data |
| [Immich 60–90-day retention review](#immich-6090-day-retention-review) | Completed | Low | 2026-12-13 | Monitor first genuine expiration beyond 90 days; correct outdated service description separately. |
| [Additional daily photo copy-only backup](#additional-daily-photo-copy-only-backup) | Completed | Low | 2026-12-12 | Monitor Monday–Saturday 05:00 copy-only runs and weekly backup compatibility. |
| [Immich v3.4.2 deployment](#immich-v342-deployment) | Completed | Medium | 2026-12-01 | Check representative photo workflow while retaining prior images |
| [Portfolio evidence/screenshots](#portfolio-evidencescreenshots) | Completed | Low | 2026-12-11 | Maintain sanitized evidence as new milestones occur |
| [Ansible Docker application update checker](#ansible-docker-application-update-checker) | Completed | High | 2026-12-01 | Record next checker run and inspect any UNKNOWN |
| [Docker/containerd digest comparison fix](#dockercontainerd-digest-comparison-fix) | Completed | Medium | 2026-12-01 | Retain sanitized evidence of both image comparisons |
| [December 1 production maintenance](#december-1-production-maintenance) | Completed | High | 2026-12-01 | Review maintenance report before next change window |
| [Docker checker registry failure-path testing](#docker-checker-registry-failure-path-testing) | Completed | High | 2026-12-08 | Retain test evidence and rerun after checker changes |
| [Post-upgrade Uptime Kuma / Portainer functionality](#post-upgrade-uptime-kuma-portainer-functionality) | Completed | High | 2026-12-02 | Continue routine UI/monitor checks; actual scheduled maintenance notifications tracked in #15 |
| [Publish sanitized Ansible and Python source code](#publish-sanitized-ansible-and-python-source-code) | Completed | High | 2026-12-11 | Retain reviewed source history and recheck privacy for future changes |
| [#61 — SMART Disk Monitoring and Alerts](#61-smart-disk-monitoring-and-alerts) | Completed | Critical | 2026-12-14 | Monitor SMART trends and prioritize replacement of aging USB backup HDD when purchases are approved. |
| [#62 — Automated Configuration Backups](#62-automated-configuration-backups) | Pending Verification | Critical | 2026-12-19 | Verify first scheduled 20:00 run, matching SSD/HDD archives and isolated final Mac recovery including Immich v4. |
| [#63 — Non-Immich Data Backup Coverage](#63-nonimmich-data-backup-coverage) | Planned | Critical | Not verified | Map the approximately 201 GiB previously identified outside the Immich backup scope without assuming all must be copied. |
| [#64 — GitHub Actions and Automated Testing](#64-github-actions-and-automated-testing) | Planned | High | Not verified | Select lint, Python syntax and mocked/offline tests; define branches and required evidence. |
| [#65 — Centralized Logging](#65-centralized-logging) | Planned | High | Not verified | Measure log volume and select minimal architecture; document privacy and retention. |
| [#66 — Full Immich Recovery Exercise](#66-full-immich-recovery-exercise) | Planned | Critical | Not verified | Inventory actual backup completeness, storage needed and isolated restore environment without touching production. |
| [#67 — External Network and Firewall Validation](#67-external-network-and-firewall-validation) | Planned | High | Not verified | Document allowed ports and test scope; choose independent off-LAN vantage point. |
| [#68 — Vulnerability Scanning and Remediation](#68-vulnerability-scanning-and-remediation) | Planned | High | Not verified | Choose scoped, non-disruptive image/host scanning methods and severity policy. |
| [#69 — Advanced Ansible Configuration Management](#69-advanced-ansible-configuration-management) | Planned | High | Not verified | Select one low-risk configuration target and define dry-run and rollback gates. |
| [#70 — Full Host Recovery and Rebuilding](#70-full-host-recovery-and-rebuilding) | Planned | High | Not verified | Create bare-host inventory and ordered rebuild dependency graph. |
| [#71 — Independent Infrastructure Monitoring](#71-independent-infrastructure-monitoring) | Planned | High | Not verified | Identify which failure modes same-host monitors miss; inspect existing independent options. |
| [#72 — Linux Performance and Capacity Analysis](#72-linux-performance-and-capacity-analysis) | Planned | Medium | Not verified | Collect repeatable baseline under normal load and choose safe test window. |
| [#73 — Identity and Access Management Lab](#73-identity-and-access-management-lab) | Planned | Medium | Not verified | Define hypothetical user roles, permissions, offboarding and audit scenarios. |
| [#74 — IT Service Desk and Incident Management](#74-it-service-desk-and-incident-management) | Planned | Medium | Not verified | Select sample help desk incidents and ticket fields; define severity and escalation. |
| [#75 — DNS, HTTPS and TLS Certificate Management](#75-dns-https-and-tls-certificate-management) | Planned | Medium | Not verified | Design a non-production HTTPS hostname and identify DNS/certificate trust boundaries. |
| [#76 — Automated Daily Homelab Health Report](#76-automated-daily-homelab-health-report) | Completed | High | 2026-12-19 | Continue daily monitoring and confirm retention boundary evidence; portfolio case study published. |
| [#77 — Immich Re-upload Guard](#77-immich-re-upload-guard) | In Progress | Medium | 2027-01-01 (local prototype) | Prototype V0.2: validate checksum inputs, handle malformed JSON and test atomic persistence in isolation. |

## Project details — accomplishments, remaining work and completion gates

The same 76 workstreams are detailed below, once each. Each includes documentary evidence, a specific next action, dependencies and completion criteria.

### 1. Ubuntu maintenance & controlled reboot

- **Status / priority:** Completed / Routine
- **Last verified:** 2026-12-09 (evening handoff).
- **Evidence:** [December 7 Ubuntu and OpenGym maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-07.md) | [Earlier November 29 maintenance](../maintenance/ubuntu-maintenance-2026-11-29.md)
- **Current accomplishment:** Installed **26 of 30 eligible Ubuntu updates**, leaving **four phased GStreamer packages** deferred without forcing rollout or removing packages. Safely rebooted from kernel **7.0.0-44** to **7.0.0-48-generic**, confirmed running kernel and preserved older kernel for rollback. Nine production containers and expected mounts recovered; failed systemd services **0** after reboot and no new reboot required.
- **December 9 evening evidence:** Dec 9 evening: approved security update and reboot completed; zero APT updates and no reboot required at post-reboot check; mounts, backups, firewall and schedules verified.
- **Morning evidence (Dec 9):** Unattended updates succeeded; one remaining update and reboot pending before evening maintenance.
- **What's missing or ongoing:** Routine maintenance; post-reboot off-LAN verification outstanding.
- **Next action:** Routine maintenance; recheck updates and health periodically.
- **Dependencies:** Existing apt/unattended upgrades, kernel/reboot controls and backups.
- **Completion criteria:** Eligible package update, controlled reboot and service recovery verified December 7; future routine maintenance remains ongoing.

### 2. Ubuntu unattended security patching

- **Status / priority:** Completed / High
- **Last verified:** 2026-11-13
- **Evidence:** [security/ubuntu-unattended-upgrades-2026-11-13.md](../security/ubuntu-unattended-upgrades-2026-11-13.md)
- **Current accomplishment:** Daily timers enabled; one real November 13 package batch succeeded
- **What's missing or ongoing:** Ongoing log and reboot-required monitoring
- **Next action:** Review latest unattended-upgrades logs
- **Dependencies:** Existing APT configuration
- **Completion criteria:** Valid future logs; automatic reboots remain disabled

### 3. Docker & Compose production infrastructure

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-07.
- **Evidence:** [December 7 maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-07.md) | [Monitoring stack](../services/monitoring-stack.md)
- **Current accomplishment:** Nine production containers running following controlled Ubuntu reboot and an approved **OpenGym API/Web image update**. OpenGym Compose configuration validated; application/auth/config data backed up, prior December 1 rollback images preserved, new December 7 rollback tags created. Both OpenGym containers passed health checks, application function confirmed, no other apps redeployed and no Docker prune. Docker checker reported **zero** available application updates and **zero** unknown checks.
- **What's missing or ongoing:** Routine monitoring and periodic app maintenance. Exact newly deployed OpenGym version not provided; do not guess. One Uptime Kuma monitor **UNKNOWN**, tracked in monitoring follow-ups.
- **Next action:** Keep monitoring OpenGym functionality and Docker container health; retain saved application rollback images until explicit retirement approval.
- **Dependencies:** Docker Compose, existing application data backups and monitoring.
- **Completion criteria:** Updated OpenGym application functioning, protected data/rollback, nine-container production environment preserved December 7.

### 4. Immich photo-management service

- **Status / priority:** Completed / Critical
- **Last verified:** 2026-12-19 (Build handoff)
- **Evidence:** [maintenance/ubuntu-docker-maintenance-2026-12-01.md](../maintenance/ubuntu-docker-maintenance-2026-12-01.md)
- **Historical accomplishment:** Immich v3.4.2 deployed using staged images; API confirmed version; four containers healthy; database and Valkey preserved.
- **December 19 evidence:** Server and ML upgraded to v4.0.0; API and user functionality verified, all four Immich containers healthy. PostgreSQL 14.19 and Valkey 9 unchanged; post-v4 automation compatibility pending. See maintenance follow-ups below.
- **What's missing or ongoing:** Version recheck and application-level smoke test are routine work
- **Next action:** Verify genuine post-v4 scheduled custom automation and backup runs; preserve recovery points.
- **Dependencies:** Storage, DB and cache
- **Completion criteria:** Local UI/API functional; backing services healthy

### 5. Immich full-library weekly backup

- **Status / priority:** Completed / Critical
- **Last verified:** 2026-12-13
- **Evidence:** [maintenance/ubuntu-docker-maintenance-2026-12-01.md](../maintenance/ubuntu-docker-maintenance-2026-12-01.md)
- **Current accomplishment:** Scheduled November 29 Sunday backup completed at 03:30:12; 30-day deleted-file retention kept
- **December 13 evidence:** Weekly backup 03:00:02–03:32:54 PST, completion recorder and safety validator passed; 90-day policy confirmed.
- **What's missing or ongoing:** Routine scheduled checks.
- **Next action:** Continue weekly backup and recorder monitoring under 90-day policy.
- **Dependencies:** Both drive UUIDs, Immich Compose
- **Completion criteria:** Documented scheduled full-backup success, with future checks recurring

### 6. Daily PostgreSQL backup replication

- **Status / priority:** Completed / Critical
- **Last verified:** 2026-12-07.
- **Evidence:** [Scheduled PostgreSQL replication](../automation/immich-database-replication.md)
- **Current accomplishment:** Genuine scheduled replication completed at **03:31:37 PST December 7**; existing database archives checked and native PostgreSQL backup integrity passed. Genuine scheduled Uptime Kuma success notification delivered; replication timer active. Earlier successful Dec 1 scheduled run retained as history.
- **What's missing or ongoing:** Routine future backup freshness and notification checks; no newly completed project counted. Broader restoration coverage remains separate from operational replication.
- **Next action:** Compare a subsequent scheduled DB backup/replication integrity result with its Uptime Kuma heartbeat.
- **Dependencies:** Native Immich DB backup, independent backup mount, systemd timer and Push monitor.
- **Completion criteria:** Dated real scheduled backup replication and verified archive integrity, including successful December 7 observation.

### 7. Immich patch-only image preparation

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-09 (evening handoff).
- **Completion date:** 2026-12-09
- **Evidence:** [Patch preparation](../automation/immich-patch-preparation.md) | [December 2 timestamp failure and repair](../troubleshooting/immich-patch-backup-timestamp-2026-12-02.md)
- **Current accomplishment:** The December 2 scheduled failure was diagnosed as missing systemd completion timestamps despite successful weekly backup. Fail-closed protection and persistent completion recording were implemented. **December 6 actual weekly backup** ran **03:00:02–03:22:15 PST**, recorded matching persistent completion timestamp; backup prerequisite checker **exit 0**, and DB/full-backup freshness checks passed. December 7 controlled reboot cleared failed systemd state; historic incident retained.
- **December 9 evening evidence:** Dec 9 genuine scheduled execution 04:00:08–04:00:16 PST; safety prerequisites passed; no eligible patch or unauthorized deployment.
- **Latest evidence (Build handoff):** Dec 9 genuine 04:00 scheduled run passed backup prerequisites; Immich v3.4.2, no eligible patch, no deployment or restart.
- **What's missing or ongoing:** Routine monitoring.
- **Next action:** Continue scheduled patch-only checks; no automatic deployment.
- **Dependencies:** Repaired persistent completion timestamps, backup freshness, Docker/registry and systemd notification handler.
- **Completion criteria:** Scheduled updater runs normally under enforced prerequisites, sends genuine notification, and does not deploy production Immich. Distinguish valid no-update from an observed image pull.

### 8. Immich full disaster-recovery restore

- **Status / priority:** Completed / Critical — **original acceptance scope was representative database and original-photo recovery**, not an entire-library restoration.
- **Last verified:** 2026-12-01, approximately 10:37 PM PST (recovery), 10:38 PM stopped (test stack), 10:40 PM final Ansible check.
- **Evidence:** [troubleshooting/immich-disaster-recovery-2026-12-01.md](../troubleshooting/immich-disaster-recovery-2026-12-01.md) | [Recovery runbook](immich-recovery-runbook.md)
- **Current accomplishment:** Restored December 1 02:00 **118 MiB** PostgreSQL v3.4.1 backup with SQL error handling to isolated PostgreSQL, **419 MB** restored DB, **85** public tables, **8** extensions and **20,733 database asset records** (13,807 images and 6,926 videos). Physically restored **10 original photos** (14,639,204 bytes) and verified **10/10 filesystem SHA-256** and **10/10 authenticated Immich API download SHA-256**. The isolated Immich v3.4.1 API and authenticated user worked. No production storage mounts or production DB credentials reused. Three test containers stopped; production Immich remained v3.4.2 and all four Immich containers healthy.
- **What's missing or ongoing:** **Full-library photo/video restoration, external-library assets, entire boot SSD, recovery via host browser port 2284, exact DB/media point-in-time pairing, and second independent exercise remain untested.** These are future expansion of recovery coverage, not contradictions of this representative acceptance milestone.
- **Next action:** Create a separate extended recovery coverage test plan for video files and mismatched database/media backup dates; keep original #8 closed at its documented scope.
- **Dependencies:** Isolated test environment, compatible v3.4.1 images and validated backup copies; future expanded test needs additional scratch storage.
- **Completion criteria:** Original criterion—**isolated PostgreSQL database + representative original media restored, checked and served through authenticated application API without touching production**—verified December 1. Do not claim all 20,733 physical media files recovered.

### 9. Immich backup failure-path hardening

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-08
- **Completion date:** 2026-12-08
- **Evidence:** [automation/immich-backup.md](../automation/immich-backup.md)
- **Current accomplishment:** Removed error masking and improved stopped-state handling; syntax checked
- **Latest evidence (Build handoff):** 17/17 isolated preflight, recovery and completion-marker tests passed; production script and marker unchanged, backup checker exit 0.
- **What's missing or ongoing:** Mocked failures, not live interruption; source UUID is not independently validated by weekly script.
- **Next action:** Review optional source UUID hardening separately
- **Dependencies:** Backup script copy, safe sandbox
- **Completion criteria:** Failures leave service/data recoverable; errors surfaced

### 10. Immich external-library re-index investigation

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-09
- **Completion date:** 2026-12-09
- **Evidence:** [troubleshooting/immich-external-library-reindexing.md](../troubleshooting/immich-external-library-reindexing.md)
- **Current accomplishment:** Probable re-indexing cause and scanning mitigation identified
- **Latest evidence (Build handoff):** Read-only investigation found 3,087 photos and 965 videos (4,052 total), both paths accessible, read-only mount, periodic scanning and experimental watching disabled; backup prerequisites passed.
- **What's missing or ongoing:** No forced re-index or production writes; individual historical deleted-ID comparison and long-term recurrence not established by this handoff.
- **Next action:** Continue read-only observation of external-library behavior
- **Dependencies:** Read-only archive, DB inspection
- **Completion criteria:** Repeat observation confirms mechanism and stable mitigation

### 11. Burst Review automation

- **Status / priority:** Completed / Medium
- **Last verified:** 2026-12-09
- **Completion date (reconciled):** 2026-12-11
- **Evidence:** [automation/immich-burst-review.md](../automation/immich-burst-review.md)
- **Current accomplishment:** Automation implemented; interacts with re-indexing investigation
- **December 11 evidence:** December 11 reconciliation: 14/14 gates, 39 isolated tests, two genuine scheduled executions verified.
- **Latest evidence (Build handoff):** V2 deployed with approval at ~11:23 PST; 39/39 isolated tests passed; six-second grouping, three-photo minimum, face exclusion, dry-run, deduplication, ownership, pending-request and API validation plus collision guard. Correct album distinguished from duplicate name. 181 candidates, 175 protected, 558 KEEP records, 4,265 seen records; album 69→75, 6/6 additions verified, zero failures/unresolved requests, repeat dry-run zero additions, original integrity 5/5. V1 and historical rollback versions preserved.
- **What's missing or ongoing:** Routine monitoring.
- **Next action:** Continue routine nightly monitoring
- **Dependencies:** Immich API and incident resolution
- **Completion criteria:** No reintroduced unwanted assets or duplicate album entries; first genuine scheduled V2 run must pass.

### 12. Screenshot Review automation

- **Status / priority:** Completed / Medium
- **Last verified:** 2026-12-08
- **Completion date:** 2026-12-08
- **Evidence:** [troubleshooting/immich-external-library-reindexing.md](../troubleshooting/immich-external-library-reindexing.md)
- **Current accomplishment:** Python script/systemd timer identified; no evidence it reuploads files
- **Latest evidence (Build handoff):** Daily schedule verified with Dec 6 six additions and Dec 7–8 zero missing; 11/11 isolated tests passed, deduplication and dry-run verified. Read-only elevated query resolved interactive Docker permission issue without changing permissions.
- **What's missing or ongoing:** Exact screenshot metadata dependency; API requested count is not individual response verification. No production writes during tests.
- **Next action:** Reverify after relevant Immich schema upgrades
- **Dependencies:** Immich and archive
- **Completion criteria:** Expected screenshots added once, no unexpected assets

### 13. Network watchdog

- **Status / priority:** Completed / Medium
- **Last verified:** 2026-12-09
- **Completion date:** 2026-12-08
- **Evidence:** [automation/network-watchdog.md](../automation/network-watchdog.md)
- **Current accomplishment:** Original layered design documented before V2 deployment
- **Latest evidence (Build handoff):** V2 added active-interface detection, link/gateway/internet/DNS/Tailscale checks, persistent transitions and atomic state. 17/17 V2 isolated tests passed. Dec 8 scheduled V2 failed twice due to unset HOME under systemd; approved V2.1 removed dependency, preserved rollback, passed targeted tests and scheduled runs at 22:09:48 and 22:14:58 PST. Overnight operation verified Dec 9.
- **What's missing or ongoing:** Full mocked suite not rerun against V2.1; monitoring primarily IPv4, no automatic network recovery.
- **Next action:** Continue five-minute monitoring and review transition logs
- **Dependencies:** Ubuntu systemd
- **Completion criteria:** 5-minute checks log accurate layer-specific failures without auto-repairs

### 14. Uptime Kuma monitoring and alerts

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-02
- **Evidence:** [services/monitoring-stack.md](../services/monitoring-stack.md)
- **Current accomplishment:** Five original monitors operational on Uptime Kuma v2.5.13; manual iPhone notification delivered and controlled automatic DOWN/UP notifications appeared on Mac (likely via iPhone mirroring). No direct automatic iPhone receipt claimed.
- **What's missing or ongoing:** Routine monitor/alert review; new maintenance Push monitors have separate project #15 scheduled validation.
- **Next action:** Periodically test an existing monitor alert without causing a production outage.
- **Dependencies:** Uptime Kuma and reachable monitor targets.
- **Completion criteria:** Original monitors and controlled alert flow verified December 2.

### 15. Backup/patch failure notifications

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-09 (evening handoff).
- **Completion date:** 2026-12-09
- **Evidence:** [Immich maintenance notifications](../automation/immich-maintenance-notifications.md)
- **Current accomplishment:** Three maintenance Push monitors and isolated Python systemd success/failure handler implemented. Genuine **Dec 6 weekly backup** success heartbeat and **daily DB replication** success heartbeats (including Dec 7) observed. Prior controlled UP/DOWN recovery, handler failure isolation and notifications passed. Temporary test monitor removed; December 7 snapshot: **eight permanent monitors**, **7 UP, 0 DOWN, 1 UNKNOWN**.
- **December 9 evening evidence:** Dec 9 evening all eight Uptime Kuma monitors UP; all three maintenance heartbeats verified.
- **Latest evidence (Build handoff):** Genuine scheduled patch heartbeat verified Dec 9; all three maintenance notification checks passed, including weekly backup and database replication.
- **What's missing or ongoing:** Same-host monitoring limitation remains.
- **Next action:** Continue monitoring genuine job heartbeats.
- **Dependencies:** Patch-updater scheduling and successful repair, systemd success/failure handler, Uptime Kuma monitoring service.
- **Completion criteria:** Weekly, daily DB and patch genuine scheduled heartbeats verified with correct job outcome and clean test monitor removal; no misleading all-UP status.

### 16. Pi-hole DNS and network infrastructure

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-01
- **Evidence:** [services/pihole.md](../services/pihole.md)
- **Current accomplishment:** Pi-hole Docker 2026.11.0 with Core 6.6, Web 6.6.1, FTL 6.9; container healthy and DNS resolution checked
- **What's missing or ongoing:** Routine DNS checks only
- **Next action:** Confirm selected clients still use correct Pi-hole filtering
- **Dependencies:** Docker/host network
- **Completion criteria:** DNS resolution and filtering working

### 17. Tailscale and SSH remote access

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-09 (evening handoff).
- **Evidence:** [networking/tailscale.md](../networking/tailscale.md)
- **Current accomplishment:** Tailscale and SSH socket active Nov 29
- **December 9 evening evidence:** Dec 9 morning off-LAN SSH verified; evening reboot completed subsequently.
- **Latest evidence (Build handoff):** Off-LAN Tailscale SSH verified from a remote location on Dec 9.
- **What's missing or ongoing:** Post-reboot off-LAN test outstanding.
- **Next action:** Repeat off-LAN SSH after reboot.
- **Dependencies:** Remote client and tailnet
- **Completion criteria:** Successful real off-LAN key-based SSH session

### 18. Ansible health-check playbook

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-01
- **Evidence:** [automation/ansible-health-check.md](../automation/ansible-health-check.md)
- **Current accomplishment:** Existing playbook extended with Docker application update checker; ok=14 changed=0 failed=0; APT/Docker/unknown update counters zero
- **What's missing or ongoing:** Routine operation; travel extension is separate
- **Next action:** Run again after next maintenance to confirm clean read-only reporting
- **Dependencies:** Mac SSH/Ansible
- **Completion criteria:** Expected checks with no failed/unreachable hosts

### 19. Travel Check Checklist

- **Status / priority:** Completed / High
- **Last verified:** 2026-11-29
- **Evidence:** [docs/travel-check-checklist.md](../docs/travel-check-checklist.md)
- **Current accomplishment:** Permanent manual pre-trip/travel/post-trip runbook committed
- **What's missing or ongoing:** Not an automated status dashboard
- **Next action:** Use checklist on next actual departure and note exceptions
- **Dependencies:** Mac, server, backup and remote access
- **Completion criteria:** Checklist usable and completed for each actual trip

### 20. Expanded Ansible travel readiness

- **Status / priority:** Completed / High — original automated readiness assessment scope; V3-compatible enhancement verified.
- **Last verified:** 2026-12-09 (evening handoff).
- **Evidence:** [V2 architecture](../automation/ansible-health-check-v2.md) | [V3 sudo-rs compatibility](../automation/ansible-health-check-v3.md)
- **Current accomplishment:** Separate V2 assessment verified on December 7 (19 tasks, ATTENTION). On December 8, combined existing health dashboard and expanded readiness within **`homelab-health-check-v3-compatible.yml`**, preserving V1/V2 and the original Docker checker. First native `become -K` approach had a 12-second privilege-escalation prompt timeout with Ubuntu 26.04.1 / sudo-rs 0.2.13; reverted to proven interactive sudo authentication, one prompt per run, and protected password-bearing tasks with `no_log: true`. Production V3 passed **19 tasks, changed=0 failed=0 unreachable=0 skipped=0**. A separate **120-minute sudo cache** was configured and immediately verified.
- **December 9 evening evidence:** Dec 9 evening 19 Ansible tasks passed, nine containers, eight monitors UP; approved reboot finished.
- **Latest evidence (Build handoff):** Dec 9 V3-compatible assessment passed 19 tasks, zero changes/failures; independent off-LAN SSH verified.
- **What's missing or ongoing:** Post-reboot off-LAN test outstanding; full sudo-cache duration and exhaustive readiness branches untested.
- **Next action:** Repeat independent off-LAN verification after reboot.
- **Dependencies:** Local Mac Ansible controller, existing key/interactive sudo workflow, V3 and readiness Python helper. Publication of sanitized source remains **separate Project #60**.
- **Completion criteria:** Evidence-based read-only readiness assessment and V3 integration successfully executed with safe authentication; original Project #20 completed. Follow-up testing doesn't imply a new completion milestone.

### 21. Root disk capacity monitoring

- **Status / priority:** Completed / High — **10/10 defined capacity-remediation gates satisfied**.
- **Last verified:** 2026-12-01, 10:19 PM PST rollback verification; 10:40 PM final Ansible check.
- **Evidence:** [maintenance/lvm-root-expansion-2026-12-01.md](../maintenance/lvm-root-expansion-2026-12-01.md)
- **Current accomplishment:** Identified **54.37 GiB unallocated VG capacity** inside the existing SSD, checked SMART/ext4/drive mounts and backups, saved LVM metadata to independent backup, simulated the change and obtained approval. Expanded `ubuntu-lv` by **40 GiB** with `lvextend -r`: LV **54.37→94.37 GiB**, root utilization **84%→48%**, free space **8.4→47 GiB** with no reboot, container restart, image prune or new hardware. Portainer/Uptime Kuma stopped rollback containers, their image IDs, five rollback tags, and Immich v3.4.0/v3.4.1/v3.4.2 server/ML images preserved.
- **What's missing or ongoing:** Routine capacity trending; **full boot SSD recovery untested** and separate from completed capacity project. The final **49%** root usage reading followed the isolated restore exercise and does not replace the original 48% post-extension snapshot.
- **Next action:** Include root usage in the next read-only Ansible health check; preserve the now-protected Docker rollback inventory.
- **Dependencies:** Existing `ubuntu-vg/ubuntu-lv` and ext4, valid drive mounts, metadata backup.
- **Completion criteria:** Live online expansion successful; capacity warning resolved; existing services intact; rollback resources verified; final Ansible checks clean.

### 22. Docker security hardening follow-up

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-09 (evening handoff).
- **Completion date:** 2026-12-09, 20:38 PST.
- **Evidence:** [security/audit-2026-11-10.md](../security/audit-2026-11-10.md)
- **Current accomplishment:** UFW/SSH and container privilege flags audited
- **December 9 evening evidence:** Dec 9 20:38 PST: scoped hardening 10/10 gates. No Docker API TCP listeners on 2375/2376; IPv4/IPv6 firewall persistence verified after reboot. Portainer CE 2.45.4→2.45.5, exact digest pinned, unused port 8000 removed, HTTPS 9443 retained; configuration backup verified, independent production data volume created, rollback containers/images preserved. Authentication and local environment UP; Mac connection 9443 succeeded, 8000 refused; nine containers, eight monitors UP, 19 Ansible tasks passed, zero failed system services.
- **Latest evidence (Build handoff):** Nine containers inventoried; no privileged containers identified; socket access, AppArmor/seccomp, IPv4/IPv6 firewall, persistence, Portainer exposure and resource usage assessed.
- **What's missing or ongoing:** Privileged Docker socket access, existing Tailscale trust policy, browser TLS trust and post-reboot off-LAN verification remain residual considerations; not a comprehensive security assurance.
- **Next action:** Review residual socket and TLS risks separately.
- **Dependencies:** Access to host and router
- **Completion criteria:** Document least-privilege findings and verified reachable surface

### 23. Docker network/firewall persistence

- **Status / priority:** Completed / High
- **Last verified:** 2026-11-10
- **Evidence:** [troubleshooting/docker-firewall.md](../troubleshooting/docker-firewall.md)
- **Current accomplishment:** Persistent DOCKER-USER controls and earlier reboot verification documented
- **What's missing or ongoing:** Ongoing validation after updates
- **Next action:** Recheck IPv4/IPv6 DOCKER-USER rules after next Docker update
- **Dependencies:** Docker and firewall
- **Completion criteria:** Persistent restrictions present after restart

### 24. Mac Docker/Homelable standalone install

- **Status / priority:** Completed / Medium
- **Last verified:** 2026-11-10
- **Evidence:** [projects/homelable-mac-2026-11-10.md](../projects/homelable-mac-2026-11-10.md)
- **Current accomplishment:** Frontend loaded in Chrome from 127.0.0.1:3000
- **What's missing or ongoing:** Full rack visualization tracked separately
- **Next action:** Open localhost UI on Mac before designing rack
- **Dependencies:** Mac Docker Desktop
- **Completion criteria:** Local frontend reachable

### 25. Lenovo M720q TrueNAS controller

- **Status / priority:** Completed / High
- **Last verified:** 2026-11-06
- **Evidence:** [projects/lenovo-m720q-nas/progress-2026-11-06.md](../projects/lenovo-m720q-nas/progress-2026-11-06.md)
- **Current accomplishment:** TrueNAS SCALE on SanDisk SATA boot SSD; local web UI verified
- **What's missing or ongoing:** Production NAS storage deployment is separate
- **Next action:** Recheck boot and LAN management before new expansion tests
- **Dependencies:** M720q Ethernet
- **Completion criteria:** TrueNAS boots and admin UI accessible

### 26. NAS storage expansion integration

- **Status / priority:** Blocked / On Hold / High
- **Last verified:** 2026-11-06
- **Evidence:** [projects/lenovo-m720q-nas/validation-checklist.md](../projects/lenovo-m720q-nas/validation-checklist.md)
- **Current accomplishment:** Five-bay cage proposal; broader six-bay/custom design under discussion
- **What's missing or ongoing:** Approved controller/case/power/cooling, drives, actual assembly
- **Next action:** Measure boot-SSD carrier vs PCIe riser/HBA clearance before purchases
- **Dependencies:** Hardware choice and budget
- **Completion criteria:** Drives independently detected in TrueNAS with safe cooling/power

### 27. 3D-printed six-bay NAS enclosure

- **Status / priority:** Research / High
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** Community designs discussed; no repo-recorded printed-fit validation
- **What's missing or ongoing:** CAD/print, drive size, mechanical testing
- **Next action:** Select exact six-bay CAD design and inspect its M720q mounting dimensions
- **Dependencies:** Controller, rack envelope, printer
- **Completion criteria:** Measured 6-bay fit with safely mounted 3.5-inch drives

### 28. Fusion 360 CAD six-bay model

- **Status / priority:** Research / Medium
- **Last verified:** Not verified
- **Evidence:** [projects/lenovo-m720q-nas/README.md](../projects/lenovo-m720q-nas/README.md)
- **Current accomplishment:** Fusion 360 requested in this handoff but no linked file/evidence in repo
- **What's missing or ongoing:** Actual design file and dimensioned revision
- **Next action:** Locate project-owned Fusion 360 file and confirm it exists and opens
- **Dependencies:** Chosen enclosure geometry
- **Completion criteria:** Editable dimensioned model published, no collisions

### 29. Custom 19-inch 2U NAS rack mount

- **Status / priority:** Research / Medium
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** 2U intention newly reported; no confirmed CAD/printed rack bracket
- **What's missing or ongoing:** Envelope, load support and airflow
- **Next action:** Check whether six-bay form factor can physically fit 2U and 19-inch rails
- **Dependencies:** Enclosure measurements, rack shelf/rails
- **Completion criteria:** Safe supported mounted assembly with documented clearance

### 30. HDD cooling/airflow

- **Status / priority:** Research / High
- **Last verified:** Not verified
- **Evidence:** [projects/lenovo-m720q-nas/validation-checklist.md](../projects/lenovo-m720q-nas/validation-checklist.md)
- **Current accomplishment:** 80-mm cage fan and HBA duct concepts only
- **What's missing or ongoing:** Actual fan data and thermal stress tests
- **Next action:** Specify target 3.5-inch drive model and calculate cooling/air path
- **Dependencies:** Enclosure and HDD choice
- **Completion criteria:** Safe drive/HBA temps under sustained load

### 31. External drive PSU and power safety

- **Status / priority:** Blocked / On Hold / High
- **Last verified:** Not verified
- **Evidence:** [projects/lenovo-m720q-nas/validation-checklist.md](../projects/lenovo-m720q-nas/validation-checklist.md)
- **Current accomplishment:** Separate drive PSU planned, not purchased
- **What's missing or ongoing:** Rated connectors, enclosure, sequencing, electrical review
- **Next action:** Create five/six-drive 12V/5V spin-up power budget and wiring diagram
- **Dependencies:** Drive specifications, cage choice
- **Completion criteria:** Documented adequate startup current and protected shutdown

### 32. ASM1166 vs LSI HBA selection

- **Status / priority:** Research / High
- **Last verified:** 2026-11-09 research
- **Evidence:** [projects/lenovo-m720q-nas/decision-log.md](../projects/lenovo-m720q-nas/decision-log.md)
- **Current accomplishment:** Multiple controller candidates investigated; no acquired controller
- **What's missing or ongoing:** Verified chipset, fitment, TrueNAS direct-disk access
- **Next action:** Compare M.2/PCIe ports, firmware, boot-drive fit and cooling on measured M720q
- **Dependencies:** Physical measurements
- **Completion criteria:** Selected controller passes compatibility review and disk visibility test

### 33. SATA/SAS cable and drive power distribution

- **Status / priority:** Research / High
- **Last verified:** Not verified
- **Evidence:** [projects/lenovo-m720q-nas/validation-checklist.md](../projects/lenovo-m720q-nas/validation-checklist.md)
- **Current accomplishment:** SFF-8088 and SATA breakout paths only conceptual
- **What's missing or ongoing:** Connector types, strain relief, grounding, power routing
- **Next action:** Diagram each connector from host to hot-swap bays and PSU
- **Dependencies:** Controller and enclosure choice
- **Completion criteria:** Correct independent disk paths and verified safe cabling

### 34. ZFS pool design and disk tests

- **Status / priority:** Planned / High
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** TrueNAS booted; no data pool or data HDDs
- **What's missing or ongoing:** Disk set, SMART, destructive-only-test-disk plan
- **Next action:** Compare RAIDZ2 vs mirrors and record capacity/failure tradeoffs
- **Dependencies:** Installed safe storage expansion
- **Completion criteria:** Pool created on intended empty drives; SMART/scrub verified

### 35. NAS SMB/NFS shares

- **Status / priority:** Planned / Medium
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** NAS web UI working; no shares deployed
- **What's missing or ongoing:** Working ZFS pool and network
- **Next action:** Draft read/write permission and client access plan
- **Dependencies:** NAS pool and clients
- **Completion criteria:** Shares reachable with expected permissions

### 36. NAS backup and recovery design

- **Status / priority:** Planned / High
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** ZFS redundancy/backup distinction documented
- **What's missing or ongoing:** Actual pool, backup target and restore testing
- **Next action:** Define second-copy destination, retention and test-restore procedure
- **Dependencies:** ZFS design
- **Completion criteria:** Separate verified backup and sample restore

### 37. 18U 19-inch rack layout

- **Status / priority:** In Progress / Medium
- **Last verified:** 2026-11-10
- **Evidence:** [projects/homelable-mac-2026-11-10.md](../projects/homelable-mac-2026-11-10.md)
- **Current accomplishment:** Rack concept and order documented; no physical rack verified purchased
- **What's missing or ongoing:** Physical depth, clearance and load
- **Next action:** Draft U-by-U layout with switch/patch panel/screen/shelf/UPS
- **Dependencies:** Device dimensions
- **Completion criteria:** Complete annotated layout with rack depth and airflow

### 38. Homelable 18U rack visualization

- **Status / priority:** In Progress / Medium
- **Last verified:** 2026-11-10
- **Evidence:** [projects/homelable-mac-2026-11-10.md](../projects/homelable-mac-2026-11-10.md)
- **Current accomplishment:** Standalone installed and demo loaded; no confirmed exported layout
- **What's missing or ongoing:** Canvas model, ports and cable lines
- **Next action:** Create first rack canvas, place current and future nodes, export PNG
- **Dependencies:** Homelable Mac runtime
- **Completion criteria:** Saved/exported legible rack layout

### 39. Onshape physical-fit modeling

- **Status / priority:** In Progress / High
- **Last verified:** 2026-11-10
- **Evidence:** [projects/lenovo-m720q-nas/validation-checklist.md](../projects/lenovo-m720q-nas/validation-checklist.md)
- **Current accomplishment:** Onshape workflow discussed; actual mechanical fit not proven
- **What's missing or ongoing:** Part geometry and measurements
- **Next action:** Model M720q SSD/HBA/lid clearance using measured dimensions
- **Dependencies:** M720q physical access
- **Completion criteria:** Dimensioned collision-free CAD with evidence

### 40. Rack patch panel and switch

- **Status / priority:** Research / Medium
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** Switch/patch panel researched; no purchase confirmed
- **What's missing or ongoing:** Port budget and rack size
- **Next action:** Compare port counts and 2.5GbE uplinks with rack form factor
- **Dependencies:** 18U layout
- **Completion criteria:** Selected rated hardware fits, connected and tested

### 41. 2.5GbE NAS–compute networking

- **Status / priority:** Planned / Medium
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** Target 2.5GbE; no hardware reported installed
- **What's missing or ongoing:** NAS NIC and Jellyfin node
- **Next action:** Define two-node throughput requirement and port/adaptor inventory
- **Dependencies:** NAS and compute selection
- **Completion criteria:** End-to-end stable 2.5GbE link and throughput measured

### 42. Rack monitoring screen

- **Status / priority:** Planned / Low
- **Last verified:** Not verified
- **Evidence:** [architecture/diagram.md](../architecture/diagram.md)
- **Current accomplishment:** Mid-rack dashboard screen envisioned
- **What's missing or ongoing:** Rack layout, display driver, cabling
- **Next action:** Set screen size/U placement and Pi/thin-client interface
- **Dependencies:** Power and U allocation
- **Completion criteria:** Screen securely mounted showing chosen dashboard

### 43. UPS and rack power management

- **Status / priority:** Research / High
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** UPS planned near bottom; no verified purchase
- **What's missing or ongoing:** Rack power budget and device selection
- **Next action:** Measure actual rack equipment wattage and define shutdown runtime target
- **Dependencies:** Server, PSU, switch requirements
- **Completion criteria:** UPS safely powers required loads and shutdown test passes

### 44. Jellyfin mini PC

- **Status / priority:** Research / Medium
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** Separate media compute desired; no purchase verified
- **What's missing or ongoing:** Budget, availability, NAS storage
- **Next action:** Shortlist Intel Quick Sync mini PCs and verify codec/2.5GbE support
- **Dependencies:** Finalized transcoding needs
- **Completion criteria:** Jellyfin installed with playback/transcode benchmarks

### 45. Dedicated infrastructure mini PC

- **Status / priority:** Planned / Low
- **Last verified:** Not verified
- **Evidence:** [architecture/diagram.md](../architecture/diagram.md)
- **Current accomplishment:** Dedicated infra role conceptual
- **What's missing or ongoing:** Service inventory and network plan
- **Next action:** Define services worth moving off Ubuntu and minimum hardware spec
- **Dependencies:** Rack/network
- **Completion criteria:** Infra node deployed and documented

### 46. Raspberry Pi infrastructure roles

- **Status / priority:** Research / Low
- **Last verified:** Not verified
- **Evidence:** [architecture/diagram.md](../architecture/diagram.md)
- **Current accomplishment:** Pi-based DNS/watchdog/screen ideas only
- **What's missing or ongoing:** Device purchase and role decision
- **Next action:** Choose Pi role only if it adds value beyond existing Pi-hole
- **Dependencies:** Network design
- **Completion criteria:** Chosen services tested with documented failover

### 47. AI RTX 3090 workstation

- **Status / priority:** Blocked / On Hold / Low
- **Last verified:** Not verified
- **Evidence:** [architecture/diagram.md](../architecture/diagram.md)
- **Current accomplishment:** Future GPU compute design only
- **What's missing or ongoing:** Funding, hardware and rack power/cooling
- **Next action:** Record power, cooling and 4U case budget before any purchase
- **Dependencies:** Rack/UPS
- **Completion criteria:** AI node safely assembled and benchmarked

### 48. Centralized NAS/media architecture

- **Status / priority:** Planned / Medium
- **Last verified:** 2026-11-06 design
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** Separated compute-storage proposal accepted conceptually
- **What's missing or ongoing:** NAS shares, network and compute node
- **Next action:** Document which workloads keep local DB/metadata vs NAS originals
- **Dependencies:** ZFS, networking, Jellyfin
- **Completion criteria:** Working storage-to-compute paths and monitoring

### 49. Future Immich/Jellyfin service migration

- **Status / priority:** Blocked / On Hold / High
- **Last verified:** Not verified
- **Evidence:** [architecture/future-nas.md](../architecture/future-nas.md)
- **Current accomplishment:** Existing Immich remains on Ubuntu; no migration executed
- **What's missing or ongoing:** NAS backed up and stable, shares, compute host
- **Next action:** Write non-destructive cutover/rollback checklist for photo and media data
- **Dependencies:** Restore test and new NAS
- **Completion criteria:** Verified migrated reads/writes with rollback and backup

### 50. Immich 60–90-day retention review

- **Status / priority:** Completed / Low
- **Last verified:** 2026-12-13
- **Completion date:** 2026-12-13.
- **Evidence:** [automation/immich-backup.md](../automation/immich-backup.md)
- **Current accomplishment:** 90-day policy implemented December 11; genuine Sunday run Dec 13 03:00:02–03:32:54 PST, `-mtime +90` confirmed, Nov 8/10 directories preserved beyond former policy, Dec 13 directory created, persistent completion timestamp recorded, safety validator passed; isolated boundary tests previously passed.
- **December 11 evidence:** December 11 Build handoff reports 87.5% progress toward approved 90-day retention; scheduled weekly execution and completion-recorder verification remain outstanding.
- **December 9 evening evidence:** Dec 9 capacity assessment: 916 GiB backup drive, 101 GiB used, 769 GiB available, 5.5 GiB retained across 3,337 files and six directories. Estimated 90-day retention 16.5 GiB, incremental 11 GiB (projection, not measured future use). User approved 90-day target subject to safety testing and preservation of backups.
- **What's missing or ongoing:** Actual scheduled expiration beyond 90 days remains unobserved; service description still references 30 days.
- **Next action:** Monitor first genuine expiration beyond 90 days; correct outdated service description separately.
- **Dependencies:** Backup-drive free space
- **Completion criteria:** Approved retention implemented, isolated boundary tests passed, scheduled backup and completion recorder verified; actual >90-day expiration remains a later operational observation.

### 51. Additional daily photo copy-only backup

- **Status / priority:** Completed / Low
- **Last verified:** 2026-12-12
- **Completion date:** 2026-12-12.
- **Evidence:** [automation/immich-backup.md](../automation/immich-backup.md)
- **Current accomplishment:** Implemented Dec 11; genuine Dec 12 run at 05:00 PST completed 05:02:35 in apply mode, zero deletions across three media directories; earlier controlled copying passed and weekly integrity preserved. Schedule Monday–Saturday 05:00 Pacific.
- **December 11 evidence:** December 11 Build handoff reports 90% progress; first scheduled daily copy-only verification pending.
- **December 9 evening evidence:** Dec 9 assessment: proposed daily copy-only backup with no deletion or overwriting, weekly sync preserved, mount validation/shared lock, isolated tests and production dry run. Approximately 201 GiB outside current Immich backup directory requires separate coverage assessment. Target ~24-hour recovery point for newly copied files only when successful.
- **What's missing or ongoing:** Routine monitoring; separate assessment of other data coverage remains outstanding.
- **Next action:** Monitor Monday–Saturday 05:00 copy-only runs and weekly backup compatibility.
- **Dependencies:** Reliable existing weekly backup
- **Completion criteria:** Decision documented, if adopted job verified

### 52. Immich v3.4.2 deployment

- **Status / priority:** Completed / Medium
- **Last verified:** 2026-12-01
- **Evidence:** [maintenance/ubuntu-docker-maintenance-2026-12-01.md](../maintenance/ubuntu-docker-maintenance-2026-12-01.md)
- **Current accomplishment:** Manual v3.4.2 deployment from staged images completed under shared lock; API and all four health checks passed
- **What's missing or ongoing:** Application-level smoke testing tracked separately, future upgrades still manually approved
- **Next action:** Check representative photo workflow while retaining prior images
- **Dependencies:** Backup verification and staged server/ML images
- **Completion criteria:** Deployed version verified through API, all four Immich containers healthy

### 53. Portfolio evidence/screenshots

- **Status / priority:** Completed / Low
- **Last verified:** 2026-11-29
- **Completion date (reconciled):** 2026-12-11
- **Evidence:** [README.md](../README.md)
- **Current accomplishment:** Dated milestone pages documented; screenshots/exports remain optional
- **December 11 evidence:** 8/8 gates; three sanitized technical case studies published and independently verified. [Evidence](portfolio-evidence-2026-12-11.md), publication commit 47524d0b6718c154606a778d677935d2266c8311; README navigation c729c878de4aeb9acc42e394363578e18af02815. Six supporting links verified; no private screenshots or infrastructure identifiers published.
- **What's missing or ongoing:** Routine evidence maintenance.
- **Next action:** Maintain sanitized evidence as new milestones occur
- **Dependencies:** Safe redaction
- **Completion criteria:** Linked sanitized proof supports documented results

### 54. Ansible Docker application update checker

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-01
- **Evidence:** [automation/docker-application-update-checker.md](../automation/docker-application-update-checker.md)
- **Current accomplishment:** Read-only application-group checker integrated into existing Ansible; five groups OK, unknown checks zero, staged detection verified
- **What's missing or ongoing:** Registry outage/failure behavior separately untested
- **Next action:** Record next checker run and inspect any UNKNOWN
- **Dependencies:** Ansible, Docker and registries
- **Completion criteria:** AVAILABLE→STAGED→OK observed with no automatic deployment

### 55. Docker/containerd digest comparison fix

- **Status / priority:** Completed / Medium
- **Last verified:** 2026-12-01
- **Evidence:** [troubleshooting/docker-containerd-image-digest-comparison.md](../troubleshooting/docker-containerd-image-digest-comparison.md)
- **Current accomplishment:** Corrected false AVAILABLE classification via platform manifests, 26/11 layers, SHA-256 config and Healthcheck comparison
- **What's missing or ongoing:** Failure paths tracked separately
- **Next action:** Retain sanitized evidence of both image comparisons
- **Dependencies:** OCI registry and local Docker metadata
- **Completion criteria:** Both staged images correctly classified STAGED, then OK

### 56. December 1 production maintenance

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-01
- **Evidence:** [maintenance/ubuntu-docker-maintenance-2026-12-01.md](../maintenance/ubuntu-docker-maintenance-2026-12-01.md)
- **Current accomplishment:** Manually upgraded Immich/Uptime Kuma/Portainer/OpenGym/Pi-hole and jq libraries; nine containers running, eight healthy; API verified
- **What's missing or ongoing:** UI checks and root storage issue separately tracked
- **Next action:** Review maintenance report before next change window
- **Dependencies:** Verified backups, rollback images
- **Completion criteria:** Final Ansible ok=14 changed=0 failed=0 and APT/Docker updates zero

### 57. Docker checker registry failure-path testing

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-08
- **Completion date:** 2026-12-08
- **Evidence:** [automation/docker-application-update-checker.md](../automation/docker-application-update-checker.md)
- **Current accomplishment:** Normal registry update detection and image-comparison path proved
- **Latest evidence (Build handoff):** 10/10 isolated registry tests passed, including timeout, connection refusal, HTTP 503, UNKNOWN propagation, unaffected application checks and recovery. Nine production containers running; checker zero updates/unknown.
- **What's missing or ongoing:** Software-level simulations, not live outage; full before/after image inventory not captured.
- **Next action:** Retain test evidence and rerun after checker changes
- **Dependencies:** Non-production test harness
- **Completion criteria:** Controlled error paths show UNKNOWN and do not alter running containers

### 58. Post-upgrade Uptime Kuma / Portainer functionality

- **Status / priority:** Completed / High
- **Last verified:** 2026-12-02
- **Evidence:** [services/monitoring-stack.md](../services/monitoring-stack.md) | [December 1 upgrade follow-up](../maintenance/ubuntu-docker-maintenance-2026-12-01.md)
- **Current accomplishment:** Uptime Kuma **v2.5.13** original five monitors operational; one manually triggered notification received on iPhone. Automatic DOWN/UP notifications appeared on Mac, **apparently through iPhone mirroring** (direct automatic iPhone receipt not independently established). Temporary notification-test monitor removed and history preserved. Portainer CE **v2.45.4** UI, Docker environment, container management, logs, stats and details verified. Two stopped rollback containers and three isolated recovery containers preserved.
- **What's missing or ongoing:** Routine monitoring continues. Scheduled maintenance Push monitor verification is **separate Project #15**, not a failure of #58.
- **Next action:** Maintain occasional monitor/notification functional tests; preserve rollback resources until explicitly approved for retirement.
- **Dependencies:** Docker monitoring network, existing application data volumes and trusted access.
- **Completion criteria:** Both upgraded UIs functional; original monitor configuration works; controlled notification delivery and Portainer Docker actions verified December 2.

### 59. Immich 30-day retention expiration verification

- **Status / priority:** Completed / High — **8/8 gates passed**.
- **Last verified:** 2026-12-07 (automatic scheduled cleanup executed December 6).
- **Evidence:** [Immich backup and retention documentation](../automation/immich-backup.md)
- **Current accomplishment:** The **December 6 actual scheduled full backup succeeded** and automatically removed the previously aged **November 1** top-level retention directory; newer directories remained and a **December 6 retention directory** was created. Correct production/independent backup mounts verified. The December 1 retained JPEG sample restoration with matching SHA-256 and 7/8 earlier gates remain historically documented.
- **What's missing or ongoing:** Routine weekly monitoring only. Historical 30-day verification remains completed; policy subsequently changed to 90 days under #50.
- **Next action:** Monitor current 90-day policy under #50; retain this historical milestone.
- **Dependencies:** Existing weekly rsync backup/retention logic, correct source and independent backup mounts, age-eligible top-level directory mtimes.
- **Completion criteria:** **8/8: Actual scheduled expiration of eligible old retention directory with preservation of newer directories and successful backup**, verified Dec 7 from Dec 6 run.

### 60. Publish sanitized Ansible and Python source code

- **Status / priority:** Completed / High — all original publication gates satisfied.
- **Registered:** December 3, 2026; **user approval:** December 8, 2026.
- **Actual completion date:** **December 11, 2026**.
- **Evidence:** [Automation README](../automation/README.md) | [Ansible playbook](../automation/ansible/homelab-health-check.yml) | [Docker checker](../automation/python/docker-update-check.py) | [Readiness checker](../automation/python/homelab-readiness.py) | [Example inventory](../automation/ansible/inventory.example.ini) | [Ignore rules](../automation/.gitignore).
- **Verified accomplishment:** Exactly six approved sanitized files were extracted from the user-supplied `homelab-source-20261211.zip`, inspected and published without modifications. After publishing, all six files were fetched independently from GitHub and **each Git blob SHA matched the source ZIP byte-for-byte**. Relative Python helper paths in the Ansible playbook and documentation links were verified. Both Python scripts passed syntax parsing, Ansible YAML parsed as one play with 19 tasks, and a sensitive-pattern scan/manual review found no obvious embedded credentials, tokens, SSH keys or private inventory.
- **Published code:** Ansible playbook **174 lines**; updated December 11 Docker update checker **257 lines** (with GHCR reliability improvements); readiness Python helper **309 lines**. The three source-code files total **740 lines**.
- **Limitations:** Privacy review is not a comprehensive security audit. These examples assume local backup scripts, container names, monitoring schema and other environment-specific dependencies. **Original production execution and syntax checking of sanitized published copies are separate facts.** No production server was modified during publication.
- **Completion gate:** Six source files published and content independently verified; example inventory/relative links checked; final public-facing privacy review and root README navigation completed; commit references returned. **Completed December 11.**
- **Next action:** Feature source links in recruiting material; require new privacy/syntax review for future source changes.

### 61. SMART Disk Monitoring and Alerts

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Completed / Critical. **Implementation start date:** Not supplied. **Completion date:** 2026-12-14, 21:30:02 PST. **Last verified:** 2026-12-14 (Build handoff).
- **Objective:** Collect reliable SMART health, temperature, error and self-test evidence for production disks; alert on meaningful deterioration.
- **Dependencies:** Identify drives and SMART passthrough capabilities; working alert destination; logging and permission policy.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 4–8 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** smartmontools or existing equivalents, systemd and monitoring integrations; no purchase. No paid subscriptions or new hardware authorized.
- **Next action:** Review SMART trends and prioritize replacement of the aging USB backup HDD when purchasing is approved.
- **Completion gates:** SMART inventory documented; safe scheduled checks; representative healthy/failed-condition tests; notification delivery and false-positive handling verified; no production disk interruption.
- **Portfolio value:** Storage reliability, Linux diagnostics and actionable alert engineering.
- **Portfolio case study:** [SMART Disk Monitoring and Alerts](../automation/smart-disk-monitoring.md).
- **Evidence:** December 14 Build → Roadmap handoff: all three physical drives inventoried and baselined; existing Smartmontools monitoring extended to USB backup HDD; persistent drive identifiers and original configuration backup preserved. Python SMART monitor scheduled via systemd every 30 minutes; Uptime Kuma Push credentials protected with root-only permissions. Dedicated monitor, controlled DOWN/UP transitions and phone alerts verified; first genuine scheduled execution at 21:30:02 PST and heartbeat passed.
- **Verification snapshot:** Boot SSD PASS; photo HDD PASS; USB backup HDD CAUTION (20 previously known reallocated sectors). Zero failed systemd units; nine of nine Uptime Kuma monitors UP at latest dashboard check. No Docker or Immich restarts, changes to backup schedules or retention, new purchases or subscriptions; $0 additional spending.
- **Limitations:** Monitoring does not guarantee prevention of disk failure. Long-term reliability and actual standby behavior remain to be observed; controlled alert tests are not actual disk failure. Backup HDD replacement is a priority, not purchase authorization.


### 62. Automated Configuration Backups

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Pending Verification / Critical. **Deployment verified:** 2026-12-19. **Completion date:** Not assigned. **Last verified:** 2026-12-19 (Build handoff).
- **Objective:** Create recoverable, versioned backups of server, Docker and automation configurations without leaking secrets.
- **Dependencies:** Inventory config sources/ownership, exclusions, destination capacity and encryption/restore policy; preserve existing backups.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 6–12 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing storage, Bash/Python/Ansible and scheduled jobs; no new hardware. No paid subscriptions or new hardware authorized.
- **Next action:** Verify genuine 20:00 Pacific scheduled execution, identical SSD/HDD ciphertext, and isolated final production archive recovery on MacBook (including final manifest, all nine containers' metadata and Immich v4 configuration).
- **Portfolio documentation:** [Encrypted configuration backup design, evidence and pending gates](../automation/encrypted-configuration-backups.md).
- **Completion gates:** Authorized backup runs automatically; integrity checks and isolated restore demonstrate required configs; secrets protected; failure conditions reported.
- **Portfolio value:** Systems administration, recovery planning and secure automation.
- **Evidence:** December 19 Build handoff: GPG RSA-3072 primary/encryption subkey; production keyring contains no private keys; AES-256 encrypted recovery vault on Mac and independent existing external drive; external vault read-only open and isolated key recovery passed. Manifest 55 registered sources plus three explicitly included paths. Encrypted Docker metadata for nine containers; SHA-256 verification, UUID-checked replication, duplicate/overlap protection and incomplete-set cleanup. 90-day policy, 16 MiB maximum published set, 512 MiB cap per location; daily timer 20:00 Pacific. Prototype restored 51/51 original sources, zero missing; 4/4 selected hashes, 9/9 metadata, replication/duplicate/wrong-drive/overlap/ simulated expiration and manual production run passed; timer enabled.
- **Remaining gates:** First scheduled run, matching SSD/HDD archives, final Mac recovery with final manifest and Docker metadata, new Immich v4 configuration coverage. Confirm failure reporting and storage-cap boundary behavior before claiming all original gates. Real expiry unobserved (disposable tests passed); dedicated backup failure alerts remain potential enhancement. Backups do not cover all databases, personal files or persistent Docker volumes; external drive contains recovery vault only. Backup HDD SMART caution persists; key expiry 2028-12-19 requires renewal planning.


### 63. Non-Immich Data Backup Coverage

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / Critical. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Identify and protect important data not included in Immich's configured backup directories.
- **Dependencies:** Read-only inventory of non-Immich datasets, storage budget, ownership, scope and retention requirements.
- **Difficulty:** Intermediate–Advanced; **estimated hands-on implementation time:** 8–16 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing drives and backup tools, capacity assessment; no purchases. No paid subscriptions or new hardware authorized.
- **Next action:** Map the approximately 201 GiB previously identified outside the Immich backup scope without assuming all must be copied.
- **Completion gates:** Data inventory and explicit inclusion/exclusion decisions; copy integrity and isolated restore tests; scheduled verification and no unintended deletion.
- **Portfolio value:** Data protection, backup gap analysis and recovery validation.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 64. GitHub Actions and Automated Testing

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / High. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Introduce safe CI checks for the published sanitized Ansible and Python source without touching production hosts.
- **Dependencies:** Existing approved source, secret-free test fixtures and read-only repository workflow permissions.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 5–10 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** GitHub Actions within available free usage, Python validation tools and Ansible syntax checking. No paid subscriptions or new hardware authorized.
- **Next action:** Select lint, Python syntax and mocked/offline tests; define branches and required evidence.
- **Completion gates:** GitHub workflow committed; successful and intentionally failed test runs evidenced; no real server secrets or deployment credentials; CI documented.
- **Portfolio value:** CI/CD fundamentals, test design and change quality.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 65. Centralized Logging

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / High. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Collect and search relevant system/container/service logs while controlling storage growth and access.
- **Dependencies:** Inventory existing journal/Docker logs, retention needs, disk capacity and sensitive-data risks.
- **Difficulty:** Intermediate–Advanced; **estimated hands-on implementation time:** 8–16 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing Ubuntu/Docker resources; lightweight log collector/storage within current capacity. No paid subscriptions or new hardware authorized.
- **Next action:** Measure log volume and select minimal architecture; document privacy and retention.
- **Completion gates:** Representative logs centrally visible and time-correlated; access controls and retention applied; fault-recovery tested; no sensitive logs published.
- **Portfolio value:** Operational observability, investigation and data retention.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 66. Full Immich Recovery Exercise

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / Critical. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Extend prior representative restore validation to a documented full-library, database and application recovery exercise.
- **Dependencies:** Verified backups, adequate isolated storage/compute, version compatibility, preservation of production and rollback artifacts.
- **Difficulty:** Advanced; **estimated hands-on implementation time:** 12–24 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing recovery tooling and sufficient spare test capacity; no new purchase authorized. No paid subscriptions or new hardware authorized.
- **Next action:** Inventory actual backup completeness, storage needed and isolated restore environment without touching production.
- **Completion gates:** Restore full in-scope media plus database in isolation; verify representative counts, asset integrity and application access; record RTO/RPO and gaps.
- **Portfolio value:** Disaster recovery, data integrity and operational risk management.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 67. External Network and Firewall Validation

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / High. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Independently verify exposure and remote-access reachability from outside the homelab network.
- **Dependencies:** Approved test scope, external network/client access, current UFW/DOCKER-USER/Tailscale configuration.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 4–8 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing phone/hotspot or approved independent external client; no paid scanning service. No paid subscriptions or new hardware authorized.
- **Next action:** Document allowed ports and test scope; choose independent off-LAN vantage point.
- **Completion gates:** Inbound reachability and unexpected exposure tested from off-LAN; findings documented; safe mitigations revalidated; no unauthorized scanning.
- **Portfolio value:** Network security, firewall verification and evidence-based troubleshooting.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 68. Vulnerability Scanning and Remediation

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / High. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Establish repeatable authorized vulnerability checks and safe remediation prioritization.
- **Dependencies:** Software inventory, approval for scan intensity, baseline backups and rollback procedures.
- **Difficulty:** Intermediate–Advanced; **estimated hands-on implementation time:** 8–16 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Free/open-source scanners where feasible, existing host resources. No paid subscriptions or new hardware authorized.
- **Next action:** Choose scoped, non-disruptive image/host scanning methods and severity policy.
- **Completion gates:** Repeatable scan reports with triage; at least one controlled remediation/retest if supported; accepted risks documented; no unapproved production changes.
- **Portfolio value:** Security operations, risk prioritization and patch verification.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 69. Advanced Ansible Configuration Management

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / High. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Move beyond read-only checks to safely manage selected configuration with idempotent, reviewed playbooks.
- **Dependencies:** Existing V3 playbook and inventory, safe lab target, role design, privilege model, backup/rollback plan.
- **Difficulty:** Advanced; **estimated hands-on implementation time:** 10–18 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing Ansible/Python and test environment; no purchases. No paid subscriptions or new hardware authorized.
- **Next action:** Select one low-risk configuration target and define dry-run and rollback gates.
- **Completion gates:** Idempotent repeated runs; check/diff safety; versioned changes; controlled failure and rollback evidence; no secrets committed.
- **Portfolio value:** Infrastructure as code, configuration drift and change control.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 70. Full Host Recovery and Rebuilding

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / High. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Document and rehearse restoring the Ubuntu host, application configs and dependencies on isolated infrastructure.
- **Dependencies:** Configuration backups (#62), data coverage (#63), recovery runbook and available test capacity.
- **Difficulty:** Advanced; **estimated hands-on implementation time:** 12–24 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing VM/host test resources, backup media and documented environment. No paid subscriptions or new hardware authorized.
- **Next action:** Create bare-host inventory and ordered rebuild dependency graph.
- **Completion gates:** Isolated rebuild of critical services, networking and selected data; repeatable procedure, measured restoration, failure gaps and rollback.
- **Portfolio value:** Disaster recovery, Linux provisioning and infrastructure rebuilds.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 71. Independent Infrastructure Monitoring

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / High. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Add failure alerts that do not rely solely on Uptime Kuma running on the monitored production host.
- **Dependencies:** Existing monitored services, alert routing, independent permitted device/endpoint, testable failure signals.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 6–12 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing independent device or free hosted mechanism if approved; no new hardware purchases. No paid subscriptions or new hardware authorized.
- **Next action:** Identify which failure modes same-host monitors miss; inspect existing independent options.
- **Completion gates:** Monitoring remains effective during simulated primary host outage; alert delivery, recovery and false-alert controls verified.
- **Portfolio value:** Reliability engineering, alerting architecture and outage detection.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 72. Linux Performance and Capacity Analysis

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / Medium. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Measure CPU, memory, disk I/O, network and service resource trends to plan capacity.
- **Dependencies:** Stable monitoring baseline, system permissions and read-only measurement tools.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 5–10 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing Linux metrics tools and storage; no subscriptions. No paid subscriptions or new hardware authorized.
- **Next action:** Collect repeatable baseline under normal load and choose safe test window.
- **Completion gates:** Written baseline, bottleneck analysis, thresholds, non-disruptive benchmark or trend evaluation, and recommendations with evidence.
- **Portfolio value:** Performance diagnostics and capacity planning.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 73. Identity and Access Management Lab

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / Medium. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Practice account lifecycle, least privilege and auditable authorization without affecting household users.
- **Dependencies:** Isolated lab or non-production test accounts, role/access plan and safe credential handling.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 6–12 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Local Linux test accounts, SSH and sudo; optional free tools. No paid subscriptions or new hardware authorized.
- **Next action:** Define hypothetical user roles, permissions, offboarding and audit scenarios.
- **Completion gates:** Create/remove test identities, show group/sudo/SSH least-privilege controls, verify revocation and audit logs, restore lab baseline.
- **Portfolio value:** IAM, Linux security and service desk account administration.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 74. IT Service Desk and Incident Management

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / Medium. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Simulate realistic ticket intake, triage, troubleshooting, resolution and knowledge-base workflows.
- **Dependencies:** Sanitized scenario data, a free/local ticket workflow and incident classification rules.
- **Difficulty:** Beginner–Intermediate; **estimated hands-on implementation time:** 5–10 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Free/local ticketing software or documented issue templates; no paid license. No paid subscriptions or new hardware authorized.
- **Next action:** Select sample help desk incidents and ticket fields; define severity and escalation.
- **Completion gates:** At least three documented fictional/sanitized tickets from intake to closure; evidence, communication, SLA assumptions and knowledge articles included.
- **Portfolio value:** Help Desk, user communication, incident response and documentation.
- **Evidence:** Not yet collected. Do not describe as implemented.


### 75. DNS, HTTPS and TLS Certificate Management

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Planned / Medium. **Implementation date:** Not started. **Completion date:** Not assigned. **Last verified:** Not verified.
- **Objective:** Demonstrate safe DNS troubleshooting, HTTPS termination and certificate lifecycle management.
- **Dependencies:** Existing Pi-hole/DNS topology, approved test hostname, isolation and certificate trust design.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 7–14 hours (planning estimate, not a delivery commitment).
- **Resources / cost:** Existing network, free local CA or permitted free certificate tooling; no domain purchase required. No paid subscriptions or new hardware authorized.
- **Next action:** Design a non-production HTTPS hostname and identify DNS/certificate trust boundaries.
- **Completion gates:** Test DNS resolution, valid HTTPS, expiry/renewal handling, trust failure and recovery with no unapproved public exposure.
- **Portfolio value:** Network troubleshooting, PKI basics and secure service operations.
- **Evidence:** Not yet collected. Do not describe as implemented.

### 76. Automated Daily Homelab Health Report

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations.
- **Status / priority:** Completed / High (operational scope per December 19 Build handoff; portfolio documentation published December 19). **Registered:** 2026-12-18. **Implementation start date:** Not supplied. **Completion date:** 2026-12-19. **Last verified:** 2026-12-19, 19:00:22 PST.
- **Objective:** Run a comprehensive unattended, read-only production health assessment daily at 19:00 Pacific (America/Los_Angeles), deliver a concise report to the iPhone via ntfy, and archive the full execution output locally.
- **Dependencies:** Existing Ansible V3/readiness (#18, #20, #54), SMART monitoring (#61), maintenance notifications (#15), local execution/least-privilege design, available storage, approved secure ntfy endpoint and systemd scheduling. Reuse existing checks rather than replacing them.
- **Scope:** Docker and Immich availability; CPU, RAM, disks, NVIDIA GPU and kernel errors; Uptime Kuma and SMART status; database backup/replication, weekly and daily backups; failed systemd services; update availability; scheduled automation; Ansible task results. Preserve existing manual MacBook playbook and all production schedules.
- **Difficulty:** Intermediate; **estimated hands-on implementation time:** 60–90 minutes (Build estimate; scheduled verification may take longer).
- **Resources / cost:** Existing Ubuntu, Ansible/Python or Bash, systemd, bounded local logs and ntfy. Estimated additional cost $0; verify actual resource usage and availability of a no-cost notification path. No purchases or subscriptions authorized.
- **Next action:** Continue observing scheduled report delivery and actual archive retention behavior; [sanitized technical case study](../automation/daily-homelab-health-report.md) published.
- **Completion gates (11):** Registration/ID assigned (met); implementation separately approved; unattended playbook execution verified; report formatting validated; iPhone delivery verified; controlled failure reporting tested; timer enabled; local archives and 90-day retention validated; first genuine scheduled 19:00 Pacific execution and delivery verified; production services and schedules unaffected; sanitized GitHub documentation completed.
- **Safety / limitations:** Read-only production checks; no automatic fixes, upgrades or reboots; no plaintext sudo passwords; protect credentials and private report content; archive full logs with restricted permissions, rotate only report archives; use bounded runtime and prevent overlapping executions. Distinguish failure, unknown and caution from success. Same-host reporting cannot send during a complete host outage; independent monitoring remains separate #71. Keep #65 centralized logging and #69 configuration management distinct.
- **Portfolio value:** Linux scheduling, automation, least privilege, observability, failure handling, reporting and operational documentation.
- **Evidence:** December 19 Build handoff: local unattended Ansible V3/Python reporting, original manual playbook retained, systemd 19:00 Pacific timer, 90-day local retention and 512 MiB cap configured; timeout, overlap prevention, retry and simulated failure notifications. First genuine scheduled run 19:00–19:00:22 PST, 21.718 seconds, 19/19 tasks, changed=0 failed=0, exit 0; successful notification first attempt, 9/9 containers, 10/10 monitors UP and zero failed units. Overall CAUTION due to known backup HDD SMART warning, not reporting failure.
- **Evidence boundaries:** Operational completion accepted per explicit Build handoff; sanitized portfolio case study published and verified December 19 (commit 6c7e699b). Retention configuration reported implemented; actual 90-day expiration not yet observed, separate boundary-test results not supplied. No claim of independent outage detection.

### 77. Immich Re-upload Guard

- **Track / phase:** Software / Phase 2 — Advanced Software & IT Operations; advanced software engineering.
- **Status / priority:** In Progress / Medium; local Prototype V0.1, not deployed. **Registered:** 2026-12-21. **Implementation start date:** 2027-01-01, 11:46 AM PST (original target 2027-01-04). **Completion date:** Not completed. **Last verified:** 2027-01-01, 2:52 PM PST (developer-reported local milestone; public journal verified).
- **Objective:** Independently prevent content intentionally permanently deleted through Immich from being automatically re-uploaded by mobile clients, preserving the iPhone library and automatic backup of new photos and videos. Archiving is not the requested solution.
- **Dependencies:** Immich v4 deployment (#4), existing backup and recovery safeguards, isolated compatible test environment, mobile upload protocol feasibility, secure per-account checksum registry and authenticated deletion intent. Distinct from album curation (#11/#12) and external-library investigation (#10); no change to their completed status.
- **Difficulty / effort:** Advanced (Build estimate 9/10); original estimate 6–10 hours, revised planning estimate 12–22 hours, subject to feasibility. Day 1 elapsed session: 3 hours 6 minutes; not a completion-time forecast. Use existing hardware; no additional purchases or paid subscriptions. Measure memory, storage and processing overhead in isolation.
- **Next action:** Develop local Prototype V0.2: checksum input validation, malformed JSON handling, atomic writes and isolated interruption tests. Then evaluate account isolation, deletion intent and upstream-supported upload/deletion interfaces, including failure semantics. No production deployment authorized.
- **January 1, 2027 development evidence:** Local Python Prototype V0.1 began at 11:46 AM PST, ahead of the originally planned January 4 date. Five checksum management functions and JSON persistence were implemented; **5/5 automated tests and 10/10 synthetic assertions passed**; four **local unpublished** Git commits made. [Development Day 1 journal](development/immich-reupload-day-01.md). No production API integration, upload prevention, media modification or public release. **Roadmap status reconciled to In Progress on January 1; implementation has begun but no completion credit is claimed.** The subjective 28% engineering estimate is not project completion or a gate-derived percentage.
- **Detailed portfolio investigation:** [Controlled HEIC/PNG tests, checksum results, upstream research and feasibility design](immich-reupload-guard-research.md). **Separate repository and license remain proposals only.**
- **Proposed milestones:** December research complete (January 1 at approximately 11:35 AM PST); local V0.1 checksum utilities and synthetic tests complete for their limited scope. Hardened persistence (V0.2), account-scoped registry, feasibility research, upload-filter development, isolated integration tests, mobile compatibility, separately approved production deployment/rollback, and open-source publication remain outstanding. Architecture is conceptual, not a validated upload mechanism.
- **Completion gates:** Previously deleted checksums persist across restart; identical deleted content is prevented from being stored again; legitimate new photo/video uploads work; no continuous client retry loops; rejected uploads never falsely report safe backup; manually removable blocklist entries; different content with identical filenames not blocked; existing photos and production DB unaffected; rollback tested; documentation and security review completed; open-source licensing obligations verified. Explicit deployment approval required after isolated tests pass.
- **Safety:** Protect deletion intent, scope checksums to the correct account, avoid production PostgreSQL schema changes, preserve all existing backups and iPhone files, no automatic destructive actions, and provide opt-out/rollback. Do not publish personal checksums, asset identifiers, credentials or private paths.
- **Portfolio value:** Python/API integration, Docker development, content identity, defensive testing, secure architecture, change management, rollback and open-source engineering. Proposed separate repository `Thait97/immich-reupload-guard` (not created); sanitized code, Compose instructions, templates, tests, compatibility/troubleshooting docs, license and contribution guidelines planned.
- **Evidence:** Build handoff December 21: controlled HEIC (Dec 20) and PNG (Dec 21) experiments on Immich v4.0.0 confirmed permanent deletion followed by automatic re-upload with a different asset ID and identical checksum; archived controls unchanged. Historical inventory: 511 album entries, 496 unique checksums, zero missing checksums, 93 Burst Review and 418 Screenshot Review entries; 49 matching-content records with different active IDs on December 20. Experiments support re-upload as explanation, but sources of all 49 were not individually established. No production scripts, DB schemas or iPhone backup settings modified. Investigation is not implementation or completion.

## December 19 maintenance and operational follow-ups

- **GPU remediation / monitoring:** Existing #1 maintenance and #14 monitoring follow-up; no separate project credit or ID assigned. Build reports approximately 48 hours without recurring matching Nouveau errors after GTX 1650 migration to NVIDIA 620.73.04, five-minute GPU monitoring, Uptime Kuma Push, controlled DOWN/recovery and recurring execution verified. At 19:21 PST: 27°C, 7 W, fan 35%, VRAM 17/4096 MiB, utilization 0%, CUDA 13.5. Definitive cause and hardware stress condition unproven. [Existing incident report](../troubleshooting/nouveau-gpu-timeout-2026-12-17.md).
- **Immich v4 maintenance (#4 / #3) and Netdata (#1):** v3.4.2 → v4.0.0 Server and ML; Netdata user package 2.13.0 → 2.13.1. PostgreSQL 14.19 and Valkey 9 unchanged. Fresh logical DB backup, verified cold DB copy, recent photo differences, encrypted deployment configuration, retained prior images and recovery points (SSD 1.1 GiB, HDD 455 MiB). App/API verified, four Immich healthy and nine production containers running; planned downtime/recovery observed, zero failed units, zero pending/unknown Docker updates. No reboot/prune. Track PostgreSQL 14→19 migration as a separate deferred change (not approved or assigned a new project ID); cache mount, ML model validation, custom API automation compatibility, recovery cleanup after stability, NetworkManager restart pending.
- **Dated health (19:21 PST handoff):** Root 64% / 33 GiB free, photos 34% / 575 GiB free, backup 13% / 765 GiB free; zero pending APT and Docker updates at check. Overall CAUTION due to known backup HDD SMART warning. No new completion credit for maintenance.

## Next scheduled verification (Pacific Standard Time)

| Date (2026) | Time | Projects | Required evidence |
| --- | --- | --- | --- |
| December 19 | After 20:00 | #62 | Genuine scheduled encrypted configuration archive and final isolated restoration |
| December 20 | After 02:30 / 02:40 / 02:50 | TikTok / #12 / #11 | Verify v4 API compatibility and real executions; no new completion credit |
| December 20 | After 03:30 | #6 routine | Database replication after v4 migration |
| December 20 | After 19:00 | #76 routine | Daily report and delivery |
| December 21 | After 05:00 | #51 routine | Daily copy-only backup |
| December 23 | After 04:00 | #7 routine | Patch preparation |
| December 20 | After 03:00 | #5 / #50 routine | Weekly backup, completion recorder and retention safety |
| When eligible | Weekly schedule | #50 routine | Observe actual expiration beyond 90 days |
| When practical | Off-LAN | #17 / #20 follow-up | Independent remote access and external exposure checks |

December 12–13 backup completion gates remain historical; verify post-v4 behavior without assuming success. Previously recorded fwupd-refresh failure was absent from the December 19 zero-failed-unit snapshot; resolution not separately demonstrated.

## Milestone history kept in original documents

| Date | Verified historical milestone |
| --- | --- |
| Nov 2–3 | Immich re-indexing cause investigated; mitigation applied, **resolution not verified** |
| Nov 6 | TrueNAS SCALE installed on M720q; Nextcloud removed from active deployment |
| Nov 10 | Immich v3.4.0 upgrade, backup checks, local security audit; Mac-only Homelable started |
| Nov 11–13 | Unattended Ubuntu security patching, DB-replication and image-prep automation installed; controlled reboot and nine-container recovery |
| Nov 29 | Targeted Docker cleanup, Docker/Ubuntu/kernel updates and Ansible post-reboot verification; Travel Check Checklist published; scheduled full Immich backup completed |
| Dec 1, 9:57 PM | Retention configuration confirmed (7,513 retained files, six directories); one JPEG sample restored with matching SHA-256, **7/8 gates passed**, automatic expiry still pending Dec 6 |
| Dec 1, earlier | Docker checker and five application-group upgrades verified; scheduled DB replication succeeded; root use reached a **historical peak 84% before expansion** |
| Dec 1, 10:19 PM | Root LV expanded by 40 GiB online, usage **84%→48%** without Docker deletions; rollback images/containers preserved |
| Dec 1, 10:37–10:40 PM | Isolated Immich PostgreSQL database and **10 original photos** restored and authenticated API SHA-256 verified; test containers stopped; final Ansible root **49%** and nine production containers running |
| Dec 2, 04:00 AM | Scheduled patch updater **failed closed** because systemd lacked prior backup completion timestamp; preserved incident evidence |
| Dec 2, evening | Implemented persistent timestamp recording; manual updater dry run exit 0 (no eligible patch, no deployment); Uptime Kuma five original monitors, manual iPhone notification, Mac-observed DOWN/UP events and Portainer functions verified; three maintenance Push monitors controlled-tested, scheduled run proof pending |
| Dec 6, 03:00–03:22 PST | Scheduled full Immich backup completed; persistent completion timestamp correctly recorded, November 1 retention directory automatically expired, newer retention preserved and genuine weekly Push confirmed |
| Dec 7 | Scheduled DB replication/notification verified (03:31:37 PST); Ansible V2 separate implementation tested (19/19 tasks, ATTENTION); 26 eligible Ubuntu packages updated, kernel 7.0.0-48 verified after reboot, OpenGym checked; root 52%, nine containers, monitor inventory 7 UP/1 UNKNOWN |
| Dec 8, 9:04 PM PST | V3-compatible single-play Ansible run verified (19 read-only tasks); sudo-rs prompt timeout diagnosed and compatible method restored; 120-minute sudo cache immediately tested; readiness ATTENTION with 20 Ubuntu updates and 1 UNKNOWN monitor |

| Dec 8, evening | #57, #9, #12 completed after 10, 17 and 11 isolated tests; #13 watchdog V2 passed 17 tests, scheduled HOME failure repaired in V2.1 and two genuine scheduled runs passed |
| Dec 9, 04:00 PST onward | #7 scheduled patch preparation and #15 genuine maintenance notifications verified; no eligible patch or automatic deployment |
| Dec 9, morning | #10 external-library investigation completed read-only; off-LAN SSH and overnight watchdog verified |
| Dec 9, ~11:23 PST | #11 Burst Review V2 deployed, 39 isolated tests, 6 verified additions, 13/14 gates; scheduled proof pending |
| Dec 9, 11:24 PST | 30/60 milestone verified by Build handoff; no additional hardware spending |

| Dec 9, 20:38 PST | #22 completed 10/10 gates; approved Ubuntu security update and reboot, Portainer CE 2.45.5 digest pin and unused port removal verified; 31/60 (51.7%). #50 90-day target approved but not deployed; #51 assessment paused. |
| Dec 11 | #60 sanitized automation publication completed; six exact ZIP sources verified against public Git blob hashes; README navigation linked; **32/60 (53.3%)** |

| Dec 11 | #11 Burst Review V2 14/14 gates and two scheduled runs; #53 portfolio evidence 8/8 gates, three published case studies; #60 source publication completed. Reconciled 34/60 (56.7%); backup projects pending scheduled proof. |

| Dec 12 | #51 genuine daily copy-only run passed (05:00–05:02:35 PST); zero deletions; iPhone upload recovered after Tailscale reconnect, 915 assets backed up |
| Dec 13 | #50 genuine weekly backup passed (03:00:02–03:32:54 PST); 90-day policy and completion recorder verified; 36/60 (60%) software-first milestone |

| Dec 14, 21:30:02 PST | #61 completed; first scheduled SMART heartbeat and controlled phone alerts verified; USB backup HDD CAUTION (20 previously known reallocated sectors); 37/51 software (72.5%), Phase 2 1/15 (6.7%). |

| Dec 18 | #76 daily health-report automation registered as Planned; software denominator expanded from 51 to 52, 37 verified completions retained (71.2%); implementation pending approval. |

| Dec 19, 19:00:22 PST | #76 operationally verified; 38/52 software (73.1%); #62 deployed pending genuine scheduled and final recovery tests. GPU remediation/monitoring, Immich v4 and Netdata maintenance recorded without new project credit. |

| Dec 21 | #77 registered for January 2027 after two controlled re-upload experiments; 38/53 software (71.7%); no additional completion credit. |

| Jan 1, 2027 | #77 actual development start, 11:46 AM–2:52 PM PST; local Prototype V0.1, five test functions and ten assertions passed per developer report; four unpublished commits. Status In Progress; 38/53 software (71.7%) unchanged. |

See the repository [README](../README.md) and linked project files for full evidence, previous versions and incident narratives. These dates must **not** be overwritten by the date of this dashboard.

## Maintenance protocol for this page

After a meaningful milestone (latest: **December 21, 2026**):
1. Capture sanitized evidence (actual commands/log excerpts, screenshots only when safe).
2. Change **only** the affected project's status once the completion criteria are met.
3. Record the **actual verification date**, not simply the documentation-edit date.
4. Update current accomplishment, remaining work, next *one concrete action*, and dependency.
5. Keep separate planned enhancements as separate entries rather than redefining a completed implementation as failed.
6. Recalculate the summary counts from the **same master table**; do not invent percentages.
7. Update the four-phase roadmap when dependencies or priorities shift.
8. Preserve dated incident and architecture notes; don't delete prior achievements.
9. Never publish credentials, secret keys, raw backups, home public IPs or sensitive routing values.

**Source of truth scope:** This page tracks the documentary state of projects; real-time machine health always requires a fresh read-only check. No hardware purchase or production deployment is authorized by these status labels.

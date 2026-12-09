# Johnny's Homelab — Project Status & Roadmap

**Last updated:** December 8, 2026 (V3 enhancement and source-publication progress)  
**Repository:** [Thait97/johnny-homelab](https://github.com/Thait97/johnny-homelab)  
**Purpose:** Single source of truth for documented work, open tasks, blockers, and acceptance criteria.

> **Evidence boundary:** Statuses reflect repository documentation and supplied build handoffs, not live inspection of the Ubuntu server, Mac or NAS. **Last verified** means the last dated evidence in the documentation, not the date this page was written. When a design was only discussed, the entry says **Not verified**. Unproven CAD, purchases and scheduled jobs are not marked complete.

## Portfolio progress at a glance

| Metric | Count |
| --- | ---: |
| **Total tracked projects/workstreams** | **60** |
| Completed | 23 |
| In Progress | 8 |
| Pending Verification | 5 |
| Planned | 8 |
| Research | 12 |
| Blocked / On Hold | 4 |
| **Planned + Research combined** | **20** |

Counts are derived solely from the 60 unique entries in the master dashboard. **Completion: 38.3% (23/60)**, calculated from actual Completed status entries, not estimated work effort. Completed implementations can still require routine maintenance; separate unfinished verification projects are tracked independently.

### Three recommended next projects

1. **#60 — Approved source-code publication:** Obtain the six *actual* sanitized staged files, review them and publish/verify them; **do not fabricate replacements**. Publication is In Progress but incomplete.
2. **#7 / #15 — December 9 scheduled checks:** Verify genuine patch-preparation service execution and actual matching Uptime Kuma Push heartbeat.
3. **Readiness follow-up (#20):** Inspect one UNKNOWN monitor, 20 available Ubuntu updates, and verify actual off-LAN access. V3 passed 19 tasks but still reported **ATTENTION**.

**December 8 evidence:** `homelab-health-check-v3-compatible.yml` passed 19 tasks with no changes/failures. One-password-prompt sudo-rs compatibility was verified; the full 120-minute configured sudo cache duration was not independently time-tested.

**Current status snapshot from the December 8, 9:04 PM PST Build handoff:** Nine production containers running; root **51%**, photo **35%**, backup **12%**; **4.2 GiB available RAM**; Docker updates **0**, unknown **0**, failed systemd **0**; Ubuntu updates **20**; Uptime Kuma **7 UP, 1 UNKNOWN**; reboot not required. Overall readiness **ATTENTION**, not READY. **Not a live readout.**

**#20 and #59 remain completed**, **#7/#15 pending verification**, **#60 In Progress until source links and contents are verified**. Hardware spending remains on hold.

## Status definitions

- **Completed:** Implemented, tested and verified for the defined scope; ordinary maintenance can continue.
- **In Progress:** Being built, configured, refined or investigated with work underway.
- **Pending Verification:** Implemented or mitigated, but an important test or operational observation remains missing.
- **Planned:** Direction accepted, implementation not started.
- **Research:** Alternatives, measurements or feasibility still under evaluation.
- **Blocked / On Hold:** Awaiting design decision, dependencies, funding or hardware; no implied purchase approval.

**Priorities:** Critical = protect irreplaceable data; High = security/reliability blockers or important dependencies; Medium = useful next build; Low = optional/capability later.

## Master project dashboard

| Project | Status | Priority | Last verified | Next action |
| --- | --- | --- | --- | --- |
| [Ubuntu maintenance & controlled reboot](#ubuntu-maintenance-controlled-reboot) | Completed | Routine | 2026-12-07 | Continue routine apt checks; leave four phased GStreamer updates deferred until eligible |
| [Ubuntu unattended security patching](#ubuntu-unattended-security-patching) | Completed | High | 2026-11-13 | Review latest unattended-upgrades logs |
| [Docker & Compose production infrastructure](#docker-compose-production-infrastructure) | Completed | High | 2026-12-07 | Maintain nine-container monitoring and preserve OpenGym rollback images after verified update |
| [Immich photo-management service](#immich-photo-management-service) | Completed | Critical | 2026-12-01 | Test representative photo browsing/upload workflow after v3.4.2 |
| [Immich full-library weekly backup](#immich-full-library-weekly-backup) | Completed | Critical | 2026-11-29 | Inspect December 6 weekly backup log after scheduled run |
| [Daily PostgreSQL backup replication](#daily-postgresql-backup-replication) | Completed | Critical | 2026-12-07 | Check a future scheduled archive-integrity result and genuine heartbeat |
| [Immich patch-only image preparation](#immich-patch-only-image-preparation) | Pending Verification | High | 2026-12-07 | Verify real Dec 9 04:00 scheduled updater execution and patch Push heartbeat; backup timestamp repair passed |
| [Immich 30-day retention expiration verification](#immich-30-day-retention-expiration-verification) | Completed | High | 2026-12-07 | Continue scheduled 30-day cleanup monitoring; proposed 60 days remains research |
| [Immich full disaster-recovery restore](#immich-full-disaster-recovery-restore) | Completed | Critical | 2026-12-01 | Plan separate full-library/video and second independent recovery exercises; original representative recovery criterion is met |
| [Immich backup failure-path hardening](#immich-backup-failure-path-hardening) | Pending Verification | High | 2026-11-13 | Review saved script changes and design safe failure-injection test |
| [Immich external-library re-index investigation](#immich-external-library-re-index-investigation) | Pending Verification | High | 2026-11-03 | Compare documented deleted asset IDs to current DB records read-only |
| [Burst Review automation](#burst-review-automation) | In Progress | Medium | 2026-11-03 | Run controlled review with kept-photo/album deduplication checks |
| [Screenshot Review automation](#screenshot-review-automation) | Pending Verification | Medium | 2026-11-03 | Inspect timer and perform single non-destructive album sync test |
| [Network watchdog](#network-watchdog) | In Progress | Medium | Not verified | Locate actual script/units; test interface→gateway→internet→Tailscale read-only |
| [Uptime Kuma monitoring and alerts](#uptime-kuma-monitoring-and-alerts) | Completed | High | 2026-12-02 | Continue periodic monitor and alert tests; track maintenance heartbeats in #15 |
| [Backup/patch failure notifications](#backuppatch-failure-notifications) | Pending Verification | High | 2026-12-07 | Verify genuine scheduled patch-preparation Push on Dec 9 and inspect 1 UNKNOWN monitor |
| [Pi-hole DNS and network infrastructure](#pi-hole-dns-and-network-infrastructure) | Completed | High | 2026-12-01 | Confirm selected clients still use correct Pi-hole filtering |
| [Tailscale and SSH remote access](#tailscale-and-ssh-remote-access) | Completed | High | 2026-11-29 | Test Tailscale SSH from outside home Wi-Fi before travel |
| [Ansible health-check playbook](#ansible-health-check-playbook) | Completed | High | 2026-12-01 | Run again after next maintenance to confirm clean read-only reporting |
| [Travel Check Checklist](#travel-check-checklist) | Completed | High | 2026-11-29 | Use checklist on next actual departure and note exceptions |
| [Expanded Ansible travel readiness](#expanded-ansible-travel-readiness) | Completed | High | 2026-12-08 | Follow up off-LAN test and V3 sudo-rs compatibility limits; readiness ATTENTION |
| [Root disk capacity monitoring](#root-disk-capacity-monitoring) | Completed | High | 2026-12-01 | Continue routine disk capacity monitoring; keep rollback images until app functionality verification |
| [Docker security hardening follow-up](#docker-security-hardening-follow-up) | In Progress | High | 2026-11-10 | Inventory Docker socket mounts and added Linux capabilities |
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
| [Immich 60–90-day retention review](#immich-6090-day-retention-review) | Research | Low | 2026-11-10 | Model destination free-space impact before changing 30-day policy |
| [Additional daily photo copy-only backup](#additional-daily-photo-copy-only-backup) | Research | Low | 2026-11-10 | Compare daily extra disk writes and failure overlap vs weekly backup |
| [Immich v3.4.2 deployment](#immich-v342-deployment) | Completed | Medium | 2026-12-01 | Check representative photo workflow while retaining prior images |
| [Portfolio evidence/screenshots](#portfolio-evidencescreenshots) | In Progress | Low | 2026-11-29 | Choose sanitized evidence for three strongest case studies |
| [Ansible Docker application update checker](#ansible-docker-application-update-checker) | Completed | High | 2026-12-01 | Record next checker run and inspect any UNKNOWN |
| [Docker/containerd digest comparison fix](#dockercontainerd-digest-comparison-fix) | Completed | Medium | 2026-12-01 | Retain sanitized evidence of both image comparisons |
| [December 1 production maintenance](#december-1-production-maintenance) | Completed | High | 2026-12-01 | Review maintenance report before next change window |
| [Docker checker registry failure-path testing](#docker-checker-registry-failure-path-testing) | Planned | High | Not verified | Run isolated registry-offline test and confirm UNKNOWN without changes |
| [Post-upgrade Uptime Kuma / Portainer functionality](#post-upgrade-uptime-kuma-portainer-functionality) | Completed | High | 2026-12-02 | Continue routine UI/monitor checks; actual scheduled maintenance notifications tracked in #15 |
| [Publish sanitized Ansible and Python source code](#publish-sanitized-ansible-and-python-source-code) | In Progress | High | 2026-12-08 | Obtain exact six approved staged files; publish, privacy-review, verify links and helper paths |

## Project details — accomplishments, remaining work and completion gates

The same 60 workstreams are detailed below, once each. Each includes documentary evidence, a specific next action, dependencies and completion criteria.

### 1. Ubuntu maintenance & controlled reboot

- **Status / priority:** Completed / Routine
- **Last verified:** 2026-12-07 (final snapshot approximately 21:37 PST).
- **Evidence:** [December 7 Ubuntu and OpenGym maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-07.md) | [Earlier November 29 maintenance](../maintenance/ubuntu-maintenance-2026-11-29.md)
- **Current accomplishment:** Installed **26 of 30 eligible Ubuntu updates**, leaving **four phased GStreamer packages** deferred without forcing rollout or removing packages. Safely rebooted from kernel **7.0.0-44** to **7.0.0-48-generic**, confirmed running kernel and preserved older kernel for rollback. Nine production containers and expected mounts recovered; failed systemd services **0** after reboot and no new reboot required.
- **What's missing or ongoing:** Routine system maintenance; four updates remain deferred by Ubuntu phasing. Historical December 2 updater failure remains recorded even though its failed-unit state cleared after reboot.
- **Next action:** During the next scheduled maintenance window, review phased package eligibility without forcing them; perform routine service/mount checks.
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
- **Last verified:** 2026-12-01
- **Evidence:** [maintenance/ubuntu-docker-maintenance-2026-12-01.md](../maintenance/ubuntu-docker-maintenance-2026-12-01.md)
- **Current accomplishment:** Immich v3.4.2 deployed using staged images; API confirmed version; four containers healthy; database and Valkey preserved
- **What's missing or ongoing:** Version recheck and application-level smoke test are routine work
- **Next action:** Test representative photo browsing/upload workflow after v3.4.2
- **Dependencies:** Storage, DB and cache
- **Completion criteria:** Local UI/API functional; backing services healthy

### 5. Immich full-library weekly backup

- **Status / priority:** Completed / Critical
- **Last verified:** 2026-11-29
- **Evidence:** [maintenance/ubuntu-docker-maintenance-2026-12-01.md](../maintenance/ubuntu-docker-maintenance-2026-12-01.md)
- **Current accomplishment:** Scheduled November 29 Sunday backup completed at 03:30:12; 30-day deleted-file retention kept
- **What's missing or ongoing:** Ongoing scheduled checks; distinct backup failure-hardening and restoration tasks still open
- **Next action:** Inspect December 6 weekly backup log after scheduled run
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

- **Status / priority:** Pending Verification / High
- **Last verified:** 2026-12-07.
- **Evidence:** [Patch preparation](../automation/immich-patch-preparation.md) | [December 2 timestamp failure and repair](../troubleshooting/immich-patch-backup-timestamp-2026-12-02.md)
- **Current accomplishment:** The December 2 scheduled failure was diagnosed as missing systemd completion timestamps despite successful weekly backup. Fail-closed protection and persistent completion recording were implemented. **December 6 actual weekly backup** ran **03:00:02–03:22:15 PST**, recorded matching persistent completion timestamp; backup prerequisite checker **exit 0**, and DB/full-backup freshness checks passed. December 7 controlled reboot cleared failed systemd state; historic incident retained.
- **What's missing or ongoing:** **Actual December 9 04:00 scheduled patch-preparation execution and corresponding Push heartbeat remain unverified.** A repaired prerequisite and cleared failed-service status do not prove scheduled patch success.
- **Next action:** After Dec 9 04:00 PST, read updater service result, journal and exit status; confirm backup preconditions, patch selection, actual image preparation if any, genuine patch notification and no automatic deployment.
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

- **Status / priority:** Pending Verification / High
- **Last verified:** 2026-11-13
- **Evidence:** [automation/immich-backup.md](../automation/immich-backup.md)
- **Current accomplishment:** Removed error masking and improved stopped-state handling; syntax checked
- **What's missing or ongoing:** Controlled recovery tests with failure scenarios
- **Next action:** Review saved script changes and design safe failure-injection test
- **Dependencies:** Backup script copy, safe sandbox
- **Completion criteria:** Failures leave service/data recoverable; errors surfaced

### 10. Immich external-library re-index investigation

- **Status / priority:** Pending Verification / High
- **Last verified:** 2026-11-03
- **Evidence:** [troubleshooting/immich-external-library-reindexing.md](../troubleshooting/immich-external-library-reindexing.md)
- **Current accomplishment:** Probable re-indexing cause and scanning mitigation identified
- **What's missing or ongoing:** Confirm no new records; separate Burst/Screenshot workflows; thumbnail errors
- **Next action:** Compare documented deleted asset IDs to current DB records read-only
- **Dependencies:** Read-only archive, DB inspection
- **Completion criteria:** Repeat observation confirms mechanism and stable mitigation

### 11. Burst Review automation

- **Status / priority:** In Progress / Medium
- **Last verified:** 2026-11-03
- **Evidence:** [automation/immich-burst-review.md](../automation/immich-burst-review.md)
- **Current accomplishment:** Automation implemented; interacts with re-indexing investigation
- **What's missing or ongoing:** Validate intentional keeps and rerun behavior after incident
- **Next action:** Run controlled review with kept-photo/album deduplication checks
- **Dependencies:** Immich API and incident resolution
- **Completion criteria:** No reintroduced unwanted assets or duplicate album entries

### 12. Screenshot Review automation

- **Status / priority:** Pending Verification / Medium
- **Last verified:** 2026-11-03
- **Evidence:** [troubleshooting/immich-external-library-reindexing.md](../troubleshooting/immich-external-library-reindexing.md)
- **Current accomplishment:** Python script/systemd timer identified; no evidence it reuploads files
- **What's missing or ongoing:** Post-incident rerun and deduplication verification
- **Next action:** Inspect timer and perform single non-destructive album sync test
- **Dependencies:** Immich and archive
- **Completion criteria:** Expected screenshots added once, no unexpected assets

### 13. Network watchdog

- **Status / priority:** In Progress / Medium
- **Last verified:** Not verified
- **Evidence:** [automation/network-watchdog.md](../automation/network-watchdog.md)
- **Current accomplishment:** Layered design documented; production deployment not proven
- **What's missing or ongoing:** Validated timer, journaling, failures and alerts
- **Next action:** Locate actual script/units; test interface→gateway→internet→Tailscale read-only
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

- **Status / priority:** Pending Verification / High
- **Last verified:** 2026-12-07.
- **Evidence:** [Immich maintenance notifications](../automation/immich-maintenance-notifications.md)
- **Current accomplishment:** Three maintenance Push monitors and isolated Python systemd success/failure handler implemented. Genuine **Dec 6 weekly backup** success heartbeat and **daily DB replication** success heartbeats (including Dec 7) observed. Prior controlled UP/DOWN recovery, handler failure isolation and notifications passed. Temporary test monitor removed; **eight permanent monitors**, **7 UP, 0 DOWN, 1 UNKNOWN**.
- **What's missing or ongoing:** First **genuine successful scheduled patch-preparation heartbeat** remains unverified. Same-host Uptime Kuma dependence still limits full-server failure alerts.
- **Next action:** Correlate Dec 9 04:00 updater service outcome with real patch Push event and inspect UNKNOWN Uptime Kuma monitor before considering completion.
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
- **Last verified:** 2026-11-29
- **Evidence:** [networking/tailscale.md](../networking/tailscale.md)
- **Current accomplishment:** Tailscale and SSH socket active Nov 29
- **What's missing or ongoing:** Off-LAN path validation before departure
- **Next action:** Test Tailscale SSH from outside home Wi-Fi before travel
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
- **Last verified:** 2026-12-08, 9:04 PM PST.
- **Evidence:** [V2 architecture](../automation/ansible-health-check-v2.md) | [V3 sudo-rs compatibility](../automation/ansible-health-check-v3.md)
- **Current accomplishment:** Separate V2 assessment verified on December 7 (19 tasks, ATTENTION). On December 8, combined existing health dashboard and expanded readiness within **`homelab-health-check-v3-compatible.yml`**, preserving V1/V2 and the original Docker checker. First native `become -K` approach had a 12-second privilege-escalation prompt timeout with Ubuntu 26.04.1 / sudo-rs 0.2.13; reverted to proven interactive sudo authentication, one prompt per run, and protected password-bearing tasks with `no_log: true`. Production V3 passed **19 tasks, changed=0 failed=0 unreachable=0 skipped=0**. A separate **120-minute sudo cache** was configured and immediately verified.
- **What's missing or ongoing:** Full two-hour sudo cache duration not time-tested; longer authorization is a **security tradeoff**, not hardening. Off-LAN Tailscale/SSH access and exhaustive readiness classification testing unverified. Latest result **ATTENTION** with 7 UP/1 UNKNOWN Uptime Kuma monitors and 20 available Ubuntu updates.
- **Next action:** Use non-production controlled tests to document readiness classification branches and test actual Tailscale SSH from off-home-Wi-Fi; review whether 120-minute cached sudo authentication is still justified.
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

- **Status / priority:** In Progress / High
- **Last verified:** 2026-11-10
- **Evidence:** [security/audit-2026-11-10.md](../security/audit-2026-11-10.md)
- **Current accomplishment:** UFW/SSH and container privilege flags audited
- **What's missing or ongoing:** Socket/capabilities review and router external-exposure check
- **Next action:** Inventory Docker socket mounts and added Linux capabilities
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

- **Status / priority:** Research / Low
- **Last verified:** 2026-11-10
- **Evidence:** [automation/immich-backup.md](../automation/immich-backup.md)
- **Current accomplishment:** 30 days still active; longer retention recommended for future
- **What's missing or ongoing:** Capacity and policy approval
- **Next action:** Model destination free-space impact before changing 30-day policy
- **Dependencies:** Backup-drive free space
- **Completion criteria:** Approved retention implemented and recovery behavior tested

### 51. Additional daily photo copy-only backup

- **Status / priority:** Research / Low
- **Last verified:** 2026-11-10
- **Evidence:** [automation/immich-backup.md](../automation/immich-backup.md)
- **Current accomplishment:** Optional enhancement suggested; not deployed
- **What's missing or ongoing:** Storage capacity, shared lock
- **Next action:** Compare daily extra disk writes and failure overlap vs weekly backup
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

- **Status / priority:** In Progress / Low
- **Last verified:** 2026-11-29
- **Evidence:** [README.md](../README.md)
- **Current accomplishment:** Dated milestone pages documented; screenshots/exports remain optional
- **What's missing or ongoing:** Sanitization and image capture
- **Next action:** Choose sanitized evidence for three strongest case studies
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

- **Status / priority:** Planned / High
- **Last verified:** Not verified
- **Evidence:** [automation/docker-application-update-checker.md](../automation/docker-application-update-checker.md)
- **Current accomplishment:** Normal registry update detection and image-comparison path proved
- **What's missing or ongoing:** No simulated registry outage, metadata mismatch, auth error or timeout results
- **Next action:** Run isolated registry-offline test and confirm UNKNOWN without changes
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
- **What's missing or ongoing:** Routine weekly monitoring only. Current **30-day policy unchanged**; possible 60-day expansion remains research-only under #50.
- **Next action:** Monitor future weekly retention cleanup results through normal scheduled reports; do not change retention length without separate approval.
- **Dependencies:** Existing weekly rsync backup/retention logic, correct source and independent backup mounts, age-eligible top-level directory mtimes.
- **Completion criteria:** **8/8: Actual scheduled expiration of eligible old retention directory with preservation of newer directories and successful backup**, verified Dec 7 from Dec 6 run.

### 60. Publish sanitized Ansible and Python source code

- **Status / priority:** In Progress / High — publication approved; **GitHub publication not completed**.
- **Category:** GitHub portfolio / automation
- **Registered:** 2026-12-03.
- **Technical preparation / user publication approval:** 2026-12-08.
- **Last verified:** 2026-12-08 (preparation attested in Roadmap handoff; source files themselves not supplied to Portfolio chat).
- **Evidence:** [Ansible V3 case study](../automation/ansible-health-check-v3.md) | [Docker checker design](../automation/docker-application-update-checker.md)
- **Objective:** Publish actual, independently reviewable sanitized Ansible and Python automation instead of summaries alone.
- **Current accomplishment:** User explicitly approved six locally staged files: `automation/README.md`, `automation/.gitignore`, `automation/ansible/homelab-health-check.yml`, `automation/ansible/inventory.example.ini`, `automation/python/docker-update-check.py`, `automation/python/homelab-readiness.py`. Handoff reports **174-line** V3-compatible Ansible playbook, **197-line** Docker checker, **309-line** readiness helper (**680 source lines total**), and 152-line README. Sanitized Python/Ansible syntax checks passed, original production checksums preserved, and six-file credential-pattern scan returned zero matches.
- **What's missing or ongoing:** The **actual approved staged file contents have not been transferred to this GitHub Portfolio session**, so the six source files are not yet in GitHub. Therefore repository content integrity, relative Python helper paths, published-source behavior, live links and final privacy review cannot be confirmed. Pre-publication pattern scanning is not a comprehensive audit, nor production execution of the sanitized files.
- **Next action:** Obtain the **exact six staged files** from Homelab Build/Mac without inventing or rewriting code, inspect them securely, publish only the approved package, verify content integrity, relative paths, links and final public-facing privacy scan.
- **Dependencies:** Original six staged sanitized files; approval already recorded; GitHub write access; privacy review and safe test evidence. Do not modify original production source/scripts.
- **Completion criteria:**
  - [ ] All six original approved files committed.
  - [ ] Published file contents inspected/verified against staged copies.
  - [ ] Relative helper paths and example inventory checked.
  - [ ] Automation README and root README source links work.
  - [ ] Final public privacy review passed.
  - [ ] GitHub commit IDs and source URLs returned to Roadmap Chat.

### Phase 1 — Reliability and Protection

- **Retention gate closed:** December 6 scheduled weekly backup automatically expired the November 1 retention directory, preserved newer directories and created a new December 6 directory. **8/8 gates passed**; preserve the 30-day policy, and keep potential 60-day retention under research.


**Start now; independent of NAS purchasing.**

- **Immediate:** On **December 9 at 04:00 PST**, verify scheduled patch updater execution (#7), genuine patch Push heartbeat (#15), and the UNKNOWN monitor. **Dec 6 timestamp recording, weekly backup heartbeat, and auto retention expiration were verified**; #59 and #20 completed Dec 7.
- **Next:** Prove remaining backup-script failure paths, close external-library re-indexing investigation, inspect the unverified Wednesday Dec 9 patch timer and no-deploy guarantee, and test registry failure behavior of the existing Docker checker.
- **Then:** Audit Docker socket/capability and router exposure risks; validate actual maintenance heartbeats (controlled alert tests already passed), validate separate V2 classification branches and manual off-LAN remote access and test Docker registry failure paths.
- **Routine:** Maintain Ubuntu, Docker, unattended security patching, Tailscale, Uptime Kuma, Pi-hole and root-disk capacity. Retain older rollback images until updated app functionality is verified; only remove individually confirmed obsolete images.

**Portfolio / automation:** #60 is a planned high-priority source publication workstream; prepare sanitized copies after pre-travel readiness, coordinate safe tests with #57 and obtain publication approval. No production changes required.

**Parallel work:** Security read-only audits and Ansible playbook design can proceed while waiting for scheduled backup evidence. **Dependency:** Destructive test actions must use isolated expendable data, never production drives.

### Phase 2 — NAS Hardware

**On hold for purchases; safe research/CAD work can proceed independently.**

- Compare **five-bay shelf cage** against **six-bay printed enclosure**, and decide whether a custom 2U mounting concept is physically plausible.
- Establish measured M720q SATA boot-carrier, riser, HBA/ASM1166, lid and fan clearances; do not assume dual compatibility.
- Complete six-drive power/spin-up budget, safe wiring, protection and shutdown sequencing; model HDD airflow and cooling.
- Select direct-disk controller and verified connectors; only then approve parts/HDD purchases and validate individual disk/SMART visibility.
- Create ZFS layout on verified **new empty** disks, then test scrubs, SMB/NFS access and **independent** backup/restore.

**Hard dependencies:** Enclosure choice → controller connectors and drive-power design → safe assembly → ZFS pool → shares. Never format either existing M720q SSD or current Ubuntu photo/backup disks.

### Phase 3 — Rack Infrastructure

**Concept work can run in parallel with Phase 2; purchases depend on verified dimensions.**

- Finalize all-black 18U/19-inch layout, equipment heights, rack depth, airflow, shelf loads and cables.
- Build/export rack visualization in Homelable on the Mac; validate real-world clearances in Onshape/Fusion only when real CAD files exist.
- Choose rack-ready patch panel, switch/2.5GbE adapters, dashboard display and UPS after port/power/space budgets.
- Test safe wiring, sustained airflow and UPS behavior before trusting rack operation unattended.

### Phase 4 — Future Compute and Services

**Research can proceed; deployment is dependent on stable NAS and network.**

- Scope Intel Quick Sync Jellyfin mini PC and expected local metadata/transcode needs.
- Decide if dedicated infrastructure mini PCs/Raspberry Pi improve resilience; do not duplicate healthy services merely to use hardware.
- Keep AI/RTX 3090 workstation explicitly optional and power/cooling/budget-gated.
- Only attempt media/Immich migration after tested NAS shares, complete independent backups, documented rollback and verified restore.

## Next scheduled verification (Pacific Standard Time)

| Date (2026) | Time | Projects | Required evidence |
| --- | --- | --- | --- |
| December 9 | After 04:00 | #7 | Scheduled updater exit status, backup prerequisite success, patch selection/preparation, no auto-deployment |
| December 9 | After 04:00 | #15 | Genuine patch-preparation Push heartbeat correlated with service result |
| December 9 | After 04:00 | #20 follow-up | Run V2 again; inspect one UNKNOWN monitor and readiness reason |
| When appropriate | Off-home-Wi-Fi | #20 follow-up | Manually verify actual Tailscale/SSH client access |

**Previously scheduled gates now satisfied:** Dec 6 weekly backup timestamp and actual weekly Push, Dec 6 retention expiry, and genuine daily DB replication success notification (most recent Dec 7). Project #7 and #15 stay Pending Verification until their respective patch gate.

**December 7 recorded snapshot (~21:37 PST):** 19 Ansible tasks passed, `changed=0 unreachable=0 failed=0`; kernel `7.0.0-48-generic`, root 52%, photos 35%, backup 12%, nine containers, systemd failures 0, Docker updates/unknown 0, Ubuntu phased packages 4, eight monitors (7 UP/0 DOWN/1 UNKNOWN), readiness **ATTENTION**. A green Ansible task recap does not equal READY.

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

See the repository [README](../README.md) and linked project files for full evidence, previous versions and incident narratives. These dates must **not** be overwritten by the date of this dashboard.

## Maintenance protocol for this page

After a meaningful milestone (latest: **December 1, 2026**):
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

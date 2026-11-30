# Johnny's Homelab — Project Status & Roadmap

**Last updated:** November 29, 2026  
**Repository:** [Thait97/johnny-homelab](https://github.com/Thait97/johnny-homelab)  
**Purpose:** Single source of truth for documented work, open tasks, blockers, and acceptance criteria.

> **Evidence boundary:** Statuses reflect repository documentation and supplied build handoffs, not live inspection of the Ubuntu server, Mac or NAS. **Last verified** means the last dated evidence in the documentation, not the date this page was written. When a design was only discussed, the entry says **Not verified**. Unproven CAD, purchases and scheduled jobs are not marked complete.

## Portfolio progress at a glance

| Metric | Count |
| --- | ---: |
| **Total tracked projects/workstreams** | **53** |
| Completed | 12 |
| In Progress | 8 |
| Pending Verification | 6 |
| Planned | 10 |
| Research | 12 |
| Blocked / On Hold | 5 |
| **Planned + Research combined** | **22** |

Counts come only from the 53 individual rows below. Each workstream appears once in the main table. A **Completed** row may still have recurring upkeep, but its initial implementation and documented test met a milestone; separate unproven enhancements have their own row.

### Three recommended next projects

1. **Backup recoverability:** Draft a non-destructive isolated Immich PostgreSQL/photo restore protocol; do not touch production backups or source drives.
2. **Automated backup verification:** Check recent scheduled *daily DB replication* and *weekly full-backup* logs plus independently verify recent backup files. Enabled timers alone are insufficient.
3. **Travel-readiness Ansible expansion:** Add a read-only check for all five timers and report results before building a READY/ATTENTION/NOT READY dashboard.

These first actions are independent of NAS hardware spending. NAS enclosure/controller decisions stay on hold until fit, cooling and power validation is documented.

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
| [Ubuntu maintenance & controlled reboot](#ubuntu-maintenance-controlled-reboot) | Completed | Routine | 2026-11-29 | Review next APT/reboot advisory |
| [Ubuntu unattended security patching](#ubuntu-unattended-security-patching) | Completed | High | 2026-11-13 | Review latest unattended-upgrades logs |
| [Docker & Compose production infrastructure](#docker-compose-production-infrastructure) | Completed | High | 2026-11-29 | Review nine-container status after next maintenance |
| [Immich photo-management service](#immich-photo-management-service) | Completed | Critical | 2026-11-29 | Confirm deployed app version via local API before next upgrade |
| [Immich full-library weekly backup](#immich-full-library-weekly-backup) | Pending Verification | Critical | 2026-11-29 | Inspect most recent Sunday 03:00 service log and backup file comparison |
| [Daily PostgreSQL backup replication](#daily-postgresql-backup-replication) | Pending Verification | Critical | 2026-11-29 | Inspect latest 03:30 timer run and compare newest gzip backup on both disks |
| [Immich patch-only image preparation](#immich-patch-only-image-preparation) | Pending Verification | High | 2026-11-29 | Inspect Wednesday updater journal and staged image digests |
| [Immich full disaster-recovery restore](#immich-full-disaster-recovery-restore) | Planned | Critical | Not verified | Draft isolated test-restore plan for PostgreSQL and a photo subset |
| [Immich backup failure-path hardening](#immich-backup-failure-path-hardening) | Pending Verification | High | 2026-11-13 | Review saved script changes and design safe failure-injection test |
| [Immich external-library re-index investigation](#immich-external-library-re-index-investigation) | Pending Verification | High | 2026-11-03 | Compare documented deleted asset IDs to current DB records read-only |
| [Burst Review automation](#burst-review-automation) | In Progress | Medium | 2026-11-03 | Run controlled review with kept-photo/album deduplication checks |
| [Screenshot Review automation](#screenshot-review-automation) | Pending Verification | Medium | 2026-11-03 | Inspect timer and perform single non-destructive album sync test |
| [Network watchdog](#network-watchdog) | In Progress | Medium | Not verified | Locate actual script/units; test interface→gateway→internet→Tailscale read-only |
| [Uptime Kuma monitoring and alerts](#uptime-kuma-monitoring-and-alerts) | Completed | High | 2026-11-13 | Test one existing alert delivery and record outcome |
| [Backup/patch failure notifications](#backuppatch-failure-notifications) | Planned | High | Not verified | Define ntfy/Uptime Kuma alert conditions for failed maintenance jobs |
| [Pi-hole DNS and network infrastructure](#pi-hole-dns-and-network-infrastructure) | Completed | High | 2026-11-29 | Run DNS resolution smoke check from LAN client |
| [Tailscale and SSH remote access](#tailscale-and-ssh-remote-access) | Completed | High | 2026-11-29 | Test Tailscale SSH from outside home Wi-Fi before travel |
| [Ansible health-check playbook](#ansible-health-check-playbook) | Completed | High | 2026-11-29 | Record next read-only `changed=0` execution |
| [Travel Check Checklist](#travel-check-checklist) | Completed | High | 2026-11-29 | Use checklist on next actual departure and note exceptions |
| [Expanded Ansible travel readiness](#expanded-ansible-travel-readiness) | Planned | High | Not verified | Add a read-only check for all five timers to playbook branch |
| [Root disk capacity monitoring](#root-disk-capacity-monitoring) | In Progress | High | 2026-11-29 | Define warning threshold and implement read-only root disk alert |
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
| [Immich staged v3.4.2 deployment decision](#immich-staged-v342-deployment-decision) | Blocked / On Hold | Medium | 2026-11-29 | Verify deployed version and backups before deciding manual patch update |
| [Portfolio evidence/screenshots](#portfolio-evidencescreenshots) | In Progress | Low | 2026-11-29 | Choose sanitized evidence for three strongest case studies |

## Project details — accomplishments, remaining work and completion gates

The same 53 workstreams are detailed below, once each. **Completed** entries summarize evidence and ongoing care; all other entries state what's missing, a specific next task, dependencies and what proof is needed.

### 1. Ubuntu maintenance & controlled reboot

- **Status / priority:** Completed / Routine
- **Last verified:** 2026-11-29
- **Evidence:** [maintenance/ubuntu-maintenance-2026-11-29.md](../maintenance/ubuntu-maintenance-2026-11-29.md)
- **Current accomplishment:** Docker 29.10.1, kernel 7.0.0-44; Ansible and services verified
- **What's missing or ongoing:** Future periodic maintenance, not incomplete implementation
- **Next action:** Review next APT/reboot advisory
- **Dependencies:** APT/systemd access
- **Completion criteria:** Next planned maintenance passes checks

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
- **Last verified:** 2026-11-29
- **Evidence:** [maintenance/ubuntu-maintenance-2026-11-29.md](../maintenance/ubuntu-maintenance-2026-11-29.md)
- **Current accomplishment:** Engine, Compose and containerd recovered; nine containers running
- **What's missing or ongoing:** Ongoing routine checks; Portainer has no Docker health check
- **Next action:** Review nine-container status after next maintenance
- **Dependencies:** Host networking and storage
- **Completion criteria:** Expected nine running, eight healthy, Portainer reachable

### 4. Immich photo-management service

- **Status / priority:** Completed / Critical
- **Last verified:** 2026-11-29
- **Evidence:** [maintenance/ubuntu-maintenance-2026-11-29.md](../maintenance/ubuntu-maintenance-2026-11-29.md)
- **Current accomplishment:** Running among nine containers; last positively documented version v3.4.1 on Nov 13; v3.4.2 images staged on Nov 29
- **What's missing or ongoing:** Version recheck and application-level smoke test are routine work
- **Next action:** Confirm deployed app version via local API before next upgrade
- **Dependencies:** Storage, DB and cache
- **Completion criteria:** Local UI/API functional; backing services healthy

### 5. Immich full-library weekly backup

- **Status / priority:** Pending Verification / Critical
- **Last verified:** 2026-11-29
- **Evidence:** [automation/immich-backup.md](../automation/immich-backup.md)
- **Current accomplishment:** Weekly automation and 30-day retention operating; timer active Nov 29; earlier successful runs
- **What's missing or ongoing:** Evidence of latest scheduled completion and controlled failure-recovery behavior
- **Next action:** Inspect most recent Sunday 03:00 service log and backup file comparison
- **Dependencies:** Both drive UUIDs, Immich Compose
- **Completion criteria:** Latest run 0/SUCCESS, expected files present, recovery behavior tested

### 6. Daily PostgreSQL backup replication

- **Status / priority:** Pending Verification / Critical
- **Last verified:** 2026-11-29
- **Evidence:** [automation/immich-database-replication.md](../automation/immich-database-replication.md)
- **Current accomplishment:** Manually verified Nov 13; timer active Nov 29
- **What's missing or ongoing:** Dated unattended-run success and verified fresh source/destination copy
- **Next action:** Inspect latest 03:30 timer run and compare newest gzip backup on both disks
- **Dependencies:** Daily Immich DB backup, separate disk
- **Completion criteria:** Scheduled run successful; fresh compressed copy verified on both disks

### 7. Immich patch-only image preparation

- **Status / priority:** Pending Verification / High
- **Last verified:** 2026-11-29
- **Evidence:** [automation/immich-patch-preparation.md](../automation/immich-patch-preparation.md)
- **Current accomplishment:** Safe dry runs, timer active and v3.4.2 images present Nov 29
- **What's missing or ongoing:** Demonstrate a real scheduled verified preparation by this timer, not merely image presence
- **Next action:** Inspect Wednesday updater journal and staged image digests
- **Dependencies:** Tinyproxy, Docker, backups, GHCR
- **Completion criteria:** Actual scheduled task succeeds without container deployment

### 8. Immich full disaster-recovery restore

- **Status / priority:** Planned / Critical
- **Last verified:** Not verified
- **Evidence:** [automation/immich-backup.md](../automation/immich-backup.md)
- **Current accomplishment:** Backup verification exists, but no complete restore demonstrated
- **What's missing or ongoing:** Isolated environment, restoration, metadata/photo verification
- **Next action:** Draft isolated test-restore plan for PostgreSQL and a photo subset
- **Dependencies:** Validated backup sources, spare test storage
- **Completion criteria:** Database and representative assets restored without touching production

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
- **Last verified:** 2026-11-13
- **Evidence:** [services/monitoring-stack.md](../services/monitoring-stack.md)
- **Current accomplishment:** Service operational in nine-container stack; existing monitoring use documented
- **What's missing or ongoing:** Ongoing alert coverage and response testing
- **Next action:** Test one existing alert delivery and record outcome
- **Dependencies:** Network and monitored services
- **Completion criteria:** Alert reaches receiver for a controlled outage

### 15. Backup/patch failure notifications

- **Status / priority:** Planned / High
- **Last verified:** Not verified
- **Evidence:** [automation/immich-patch-preparation.md](../automation/immich-patch-preparation.md)
- **Current accomplishment:** Desired but not verified deployed for new jobs
- **What's missing or ongoing:** Choose reliable trigger, integrate and test
- **Next action:** Define ntfy/Uptime Kuma alert conditions for failed maintenance jobs
- **Dependencies:** Systemd timer/job outputs
- **Completion criteria:** Controlled failure produces clear actionable notification

### 16. Pi-hole DNS and network infrastructure

- **Status / priority:** Completed / High
- **Last verified:** 2026-11-29
- **Evidence:** [services/pihole.md](../services/pihole.md)
- **Current accomplishment:** Pi-hole container recovered after Nov 29 reboot
- **What's missing or ongoing:** Routine DNS checks only
- **Next action:** Run DNS resolution smoke check from LAN client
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
- **Last verified:** 2026-11-29
- **Evidence:** [automation/ansible-health-check.md](../automation/ansible-health-check.md)
- **Current accomplishment:** Nov 29 recap ok=12 changed=0 unreachable=0 failed=0
- **What's missing or ongoing:** Routine operation; travel extension is separate
- **Next action:** Record next read-only `changed=0` execution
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

- **Status / priority:** Planned / High
- **Last verified:** Not verified
- **Evidence:** [automation/ansible-health-check.md](../automation/ansible-health-check.md)
- **Current accomplishment:** Design proposed only; not implemented
- **What's missing or ongoing:** Backup freshness, off-LAN access, safe thresholds
- **Next action:** Add a read-only check for all five timers to playbook branch
- **Dependencies:** Existing playbook, logs
- **Completion criteria:** Automated READY/ATTENTION/NOT READY reflects real verified evidence

### 21. Root disk capacity monitoring

- **Status / priority:** In Progress / High
- **Last verified:** 2026-11-29
- **Evidence:** [maintenance/ubuntu-maintenance-2026-11-29.md](../maintenance/ubuntu-maintenance-2026-11-29.md)
- **Current accomplishment:** Targeted cleanup improved 81%→77%, ~12 GB free
- **What's missing or ongoing:** Trend/alert automation to prevent recurrence
- **Next action:** Define warning threshold and implement read-only root disk alert
- **Dependencies:** Monitoring output
- **Completion criteria:** Disk warning observed at defined threshold; staged images preserved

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

### 52. Immich staged v3.4.2 deployment decision

- **Status / priority:** Blocked / On Hold / Medium
- **Last verified:** 2026-11-29
- **Evidence:** [maintenance/ubuntu-maintenance-2026-11-29.md](../maintenance/ubuntu-maintenance-2026-11-29.md)
- **Current accomplishment:** v3.4.2 images preserved locally; deployment not established
- **What's missing or ongoing:** Change window, backups, compatibility check
- **Next action:** Verify deployed version and backups before deciding manual patch update
- **Dependencies:** Working backup and version check
- **Completion criteria:** Manual update explicitly approved and API version verified

### 53. Portfolio evidence/screenshots

- **Status / priority:** In Progress / Low
- **Last verified:** 2026-11-29
- **Evidence:** [README.md](../README.md)
- **Current accomplishment:** Dated milestone pages documented; screenshots/exports remain optional
- **What's missing or ongoing:** Sanitization and image capture
- **Next action:** Choose sanitized evidence for three strongest case studies
- **Dependencies:** Safe redaction
- **Completion criteria:** Linked sanitized proof supports documented results


## Four-phase priority roadmap

### Phase 1 — Reliability and Protection

**Start now; independent of NAS purchasing.**

- **Immediate:** Verify latest scheduled full backup and DB replication, then draft and execute an isolated disaster-recovery restore with permission and safety controls.
- **Next:** Prove backup-script failure recovery, close external-library re-indexing investigation, verify patch-image-preparation timer and its no-deploy guarantee.
- **Then:** Audit remaining Docker socket/capability and router exposure risks; implement actionable failed-job alerts; extend read-only Ansible travel checks.
- **Routine:** Maintain Ubuntu, Docker, unattended security patching, Tailscale, Uptime Kuma, Pi-hole and root-disk capacity. Preserve staged image versions unless a manual change is approved.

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

## Milestone history kept in original documents

| Date | Verified historical milestone |
| --- | --- |
| Nov 2–3 | Immich re-indexing cause investigated; mitigation applied, **resolution not verified** |
| Nov 6 | TrueNAS SCALE installed on M720q; Nextcloud removed from active deployment |
| Nov 10 | Immich v3.4.0 upgrade, backup checks, local security audit; Mac-only Homelable started |
| Nov 11–13 | Unattended Ubuntu security patching, DB-replication and image-prep automation installed; controlled reboot and nine-container recovery |
| Nov 29 | Targeted Docker cleanup, Docker/Ubuntu/kernel updates and Ansible post-reboot verification; Travel Check Checklist published |

See the repository [README](../README.md) and linked project files for full evidence, previous versions and incident narratives. These dates must **not** be overwritten by the date of this dashboard.

## Maintenance protocol for this page

After a meaningful milestone:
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

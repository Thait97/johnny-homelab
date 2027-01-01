# Technical Case Studies

Selected projects from a personally operated Linux homelab. Each entry links to deeper evidence and identifies the tested scope and untested limitations. These are **personal infrastructure projects**, not claims of enterprise production experience.

## January 1, 2027 — First independent software-development milestone (#77)

**Local Prototype V0.1** began **January 1**, three days before the January 4 target, after completing the December checksum investigation. The final January 1 research snapshot contained **733 album memberships** across Burst (101), Screenshot (474), TikTok (158); **511 matching current Burst/Screenshot entries** under new asset IDs were reported against the December 18 baseline (the method does **not** establish individual one-to-one matching for every historic entry).

**Developer-reported implementation:** Five Python checksum-history helpers, JSON persistence, isolated temporary-directory fixtures and synthetic tests (**5/5 functions and 10/10 assertions passed**); four local Git commits in a separate unpublished repository. No Immich API integration, production deployment, actual re-upload blocking, public code or live-media testing exists. Estimated **28% engineering progress** is subjective, not official verified project completion.

[Development Day 1 journal](development/immich-reupload-day-01.md) · [Research report](immich-reupload-guard-research.md) · [Master #77](PROJECT-STATUS.md#77-immich-re-upload-guard).

## December 22–29 — Production maintenance, backup downtime and read-only re-upload research

**Controlled Immich album research:** Six read-only comparisons of December 18 baseline checksums against current Immich album entries produced **511 matching current entries under changed asset IDs** at each observation. The December 29 review albums held **721 memberships** (Burst 101, Screenshot 468, TikTok 152), versus **672 on December 22**. Baseline one-to-one matching is **not verified**; investigate unique checksum cardinality, duplicates and original IDs before claiming a 100% replacement rate. [Research method and full dates](immich-reupload-guard-research.md).

**Sunday December 27:** A successful weekly backup deliberately paused Immich during its final sync. Uptime Kuma logged a one-minute availability alert. The monitoring recovery timestamp and recorded container start are out of order, leaving exact app downtime unresolved. [Detailed analysis](../troubleshooting/immich-backup-timeout-2026-12-27.md).

**December 29 maintenance:** 27 pending APT upgrades addressed, active kernel **7.0.0-56**, NVIDIA driver **620.85.02** after controlled reboot; a transient NVML version mismatch resolved post-reboot. GHCR IPv6 image-transfer resets required a **temporary, automatically restored hostname-specific IPv4 override** to pull OpenGym web/API images; rollback images, persistent storage and a recovery archive were protected. **9/9 containers** and **10/10 monitors** UP after deployment, but **existing OpenGym user data remains unverified manually**. [Full maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-29.md) · [Registry incident](../troubleshooting/ghcr-ipv6-download-failure-2026-12-29.md).

**Residual risks:** USB backup HDD 20 reallocated sectors; root disk 71%; no independent confirmation of refreshed ntfy delivery. These are point-in-time findings, not a claim that the infrastructure has no warnings. [Project register](PROJECT-STATUS.md).

## December 20–21 — Immich re-upload behavior: controlled HEIC and PNG experiments (Project #77)

**Problem:** An iPhone can retain intentionally deleted content and later upload it back to Immich, even after permanent server deletion. The user wants to keep original photos on the phone without using archiving as a permanent workaround.

**Controlled findings:** `IMG_9074.HEIC` and `IMG_9081.PNG` returned with **new server asset IDs** after permanent deletion; their original content checksums matched. Archived controls `IMG_9075.HEIC` and `IMG_9080.PNG` retained their IDs. **Content checksums can recognize identical bytes across server IDs**, but they do not by themselves establish intentional exclusion or how mobile uploads could be intercepted.

**Next design decision:** Research upstream Immich improvements first and evaluate authenticated, account-scoped, reversible protection that will never falsely report a blocked upload as a safe backup. **No interception mechanism, production tool, separate repository or license is established yet.** Status: **Planned**, target feasibility research January 4, 2027. No completion credit.

[Full test evidence and upstream research](immich-reupload-guard-research.md) · [Project #77](PROJECT-STATUS.md#77-immich-re-upload-guard)

## December 21 — Production review automations and maintenance

**Album automation snapshot:** Burst Review **93**, Screenshot Review **435** and TikTok Review **131** = **659**, with 658 timeline items, one archived, none trashed. These three workflows organize assets already in Immich; they are **not** re-upload protections. Proposed public-source packaging has not been approved or tested outside the homelab.

**Maintenance:** Immich **v4.0.1**, Pi-hole Core/Web/FTL **6.7/6.6.2/6.9.1**, five APT updates installed, 9 containers running, 10/10 monitors UP and zero failed systemd services at the dated checkpoint. **USB backup HDD SMART caution (20 known reallocated sectors)** persists; root filesystem about 70% used and independent off-LAN verification unknown. A successful configuration backup at this snapshot is not sufficient alone to close all #62 acceptance gates.

[Automation publication readiness](../automation/album-automations-publication-readiness.md) · [December 21 maintenance log](../maintenance/ubuntu-docker-maintenance-2026-12-21.md) · [Open Source R&D](OPEN-SOURCE-RESEARCH-DEVELOPMENT.md)

## December 19 — Unattended Daily Health Reporting (Project #76)

**Challenge:** Provide a dependable daily health assessment without a MacBook being online.

**Implementation:** Reused read-only Ansible V3 checks on the Ubuntu host, scheduled through a **7 PM Pacific systemd timer**, with Python phone reporting, notification retries, overlap/timeout protection and a bounded local execution archive (**90-day policy, 512 MiB maximum configured**).

**Actual scheduled verification:** December 19 at **19:00–19:00:22 PST**, duration **21.718 seconds**, **19/19 tasks succeeded**, no changes or failures, first-attempt phone delivery, **9/9 Docker containers** and **10/10 monitors UP**. The report properly classified the known backup HDD SMART warning as **CAUTION**, not a failed automation.

**Evidence boundary:** Real 90-day expiration is not yet observed. The server is its own scheduler, so a full host outage may prevent same-host alerts.

[Full case study](../automation/daily-homelab-health-report.md) · [Master project #76](PROJECT-STATUS.md#76-automated-daily-homelab-health-report)

## December 19 — Encrypted Configuration Backup Engineering (Project #62)

**Challenge:** Preserve recoverable Linux and container configuration while keeping private decryption keys outside the production backup keyring.

**Implemented:** GPG public-key encryption with RSA-3072 keys, separately encrypted recovery vaults, **55 source records plus three explicit paths**, nine containers' encrypted Docker metadata, SHA-256 integrity verification, SSD and backup-HDD encrypted archives, wrong-drive and overlapping-job safeguards, and an **8 PM Pacific daily timer**.

**Controlled evidence:** Isolated prototype restored **51/51** original sources; selected file hashes **4/4**, Docker metadata **9/9**, recovery key, secondary replication, wrong-drive rejection, duplicate/overlap prevention, simulated expiration and manual systemd run all passed.

**Status:** **Deployed — Pending Verification** as of the **7:21 PM December 19 checkpoint**. A genuine 8 PM scheduled run, final production archive recovery and Immich v4 source/manifest checks were still outstanding. No claimed natural 90-day expiration.

[Full engineering and open gates](../automation/encrypted-configuration-backups.md) · [Master project #62](PROJECT-STATUS.md#62-automated-configuration-backups)

## December 19 — Controlled Immich v4 Application Migration

**Challenge:** Upgrade the photo service without losing the ability to recover the database, originals and pre-upgrade configuration.

**Safeguards:** Fresh logical PostgreSQL dump, verified cold data-directory copy, preserved photo differences, encrypted configuration, prior images and dual-destination recovery points. Image staging preceded downtime; PostgreSQL/Valkey stayed pinned.

**Verified:** Immich Server and Machine Learning reached **v4.0.0** from v3.4.2; API ping, user-facing functionality and four container health checks passed. **Nine production containers running**, zero failed systemd units, HTTP 200 after planned downtime, zero pending/unknown Docker app updates. **No reboot or image pruning**.

**Open:** PostgreSQL 14→19 deferred, machine-learning model and custom automation compatibility still require subsequent checks; do not interpret initial application recovery as full validation of every scheduled v4 workflow.

[Full upgrade case study](../maintenance/immich-v4-upgrade-2026-12-19.md)

## December 17 — Nouveau GPU timeouts and controlled NVIDIA driver migration

**Incident:** The previous-boot journal contained **158,647 lines matching the GPU-related filter** with repeated Nouveau `tu102_vmm_flush` timeouts, first observed at **02:36 PST**. A separate power-button event sequence and household confirmation explained the shutdown; this was **not evidence that the GPU failure caused the shutdown**.

**Investigation and change control:** Compared package simulations and migrated the GTX 1650 to **NVIDIA driver 620.73.04** using precompiled kernel modules rather than DKMS (**27 new packages rather than 59** in the alternative plan). Preserved previous kernels and backups; created a **67 MB rollback archive** with six successful integrity checks. Performed a controlled reboot.

**Immediate verification:** At the documented check, there were **zero matching GPU errors after migration**; GPU **27.19°C**, reported fan **35%**, power **7.50 W**. **9/9 Docker containers running**, **9/9 Uptime Kuma UP**, **0 failed systemd services**, **2/2 storage mounts**, **19 successful Ansible V3 tasks**, and a real DOWN/UP Push alert verified. This reflects the specific post-change checkpoint and does **not** establish extended stability.

**December 19 follow-up:** Approximately 48 hours without matching recurring GPU errors were observed after the migration; a **five-minute GPU monitoring schedule**, dedicated Uptime Kuma Push alerts, controlled DOWN/recovery transitions, and recurring execution were verified. GPU telemetry at the checkpoint: **27°C**, **7 W**, **35% fan**, **17/4096 MiB VRAM** and **0% utilization**. The root cause of the original driver errors, overheating and definitive hardware condition remain **unproven**, and no broad stress test or indefinite stability guarantee was claimed. GPU monitoring was reconciled as existing operational work without additional project completion credit. Overall software progress: **38/52 (73.1%)**.

**Portfolio skills:** Kernel journal forensics, incident triage, module/driver compatibility, package simulation, backup and rollback validation, controlled reboot, post-change regression testing and monitoring verification.

[Full detailed incident report](../troubleshooting/nouveau-gpu-timeout-2026-12-17.md) · [Current project tracker](PROJECT-STATUS.md)

## December 14 — SMART Disk Monitoring and Alerts (Project #61)

**Problem:** Make degradation of production storage drives visible before problems are noticed only through failed backups or application errors, including an aging USB-connected backup HDD.

**Implementation:** Inventoried and baselined **three physical drives**, preserved stable drive identifiers and the previous Smartmontools configuration, extended USB HDD coverage, and installed **Python SMART checks on a 30-minute systemd schedule**. A dedicated Uptime Kuma Push monitor uses credentials protected by root-only permissions.

**Verified:** Boot SSD **PASS**; primary Immich HDD **PASS**; USB backup HDD **CAUTION** (**20 previously known reallocated sectors**). Controlled **DOWN/UP** transitions and **phone alert delivery** passed. A genuine scheduled run and heartbeat were verified **December 14 at 21:30:02 PST**. The dated snapshot recorded **9/9 monitors UP** and **zero failed systemd units**.

**Limits:** No actual drive failure was induced, and SMART cannot guarantee future disk survival. Long-term health trends and USB standby behavior remain subject to observation. Replacement planning for the aging backup HDD is a priority, but **hardware spending remains on hold**. Source code and device identifiers were not included in the handoff and have not been invented or published.

[Read the full technical case study](../automation/smart-disk-monitoring.md) · [Master register #61](PROJECT-STATUS.md#61-smart-disk-monitoring-and-alerts)

## December 13 — Layered Backup Engineering (Projects #50 and #51)

**Challenge:** Reduce exposure between weekly full-library photo backups while preserving deleted originals and validating independent PostgreSQL recovery archives.

**Design:** Continue Sunday **03:00 Pacific** full-library rsync, add Monday–Saturday **05:00** copy-only media backup across three configured directories, keep native daily PostgreSQL replication independent, and increase deleted-file directory retention from 30 to **90 days** (`-mtime +90`). Use mount checks, shared maintenance locks, persistent backup completion recording and maintenance notifications.

**Verification:** December 12 real daily apply-mode run ended **05:02:35 PST** with **zero deletions**; December 13 scheduled weekly run ended **03:32:54 PST**, verified the new retention setting, preserved November 8/10 directories and created a December 13 directory. Isolated failure-path tests previously passed **17/17**.

**Limitations:** No actual scheduled >90-day expiration has yet been observed. Daily copy-only protection applies only to configured directories, not the entire 201 GiB previously identified outside the original Immich backup scope. `fwupd-refresh.service` failed in the dated Dec 13 host snapshot; avoid characterizing every systemd unit as healthy.

[Architecture diagram](backup-architecture-2026-12-13.md) · [Detailed backup evidence](../automation/immich-backup.md)

## 1. Linux root storage expansion — LVM and ext4

**Problem:** After Docker application updates, the Ubuntu root filesystem reached **84%** usage (8.4 GiB free). Deleting old images would have destroyed useful rollback options.

**Investigation:** Reviewed disk usage, SSD health, filesystem, mounts and LVM layout. Found approximately **54.37 GiB** free inside the existing volume group.

**Decision:** Compared image pruning, drive replacement and online LVM expansion. After backups, SMART checks and a simulation, selected an approved **40 GiB** logical-volume expansion.

**Implementation and proof:** `sudo lvextend -r -L +40G /dev/ubuntu-vg/ubuntu-lv`. Root LV increased **54.37 → 94.37 GiB**; filesystem usage **84% → 48%** immediately afterward, with roughly **47 GiB** free. No Docker resources deleted, container restart or reboot needed. Final later reading was 49%.

**Tradeoff/limit:** Remaining VG capacity approximately 14.37 GiB. No full boot-SSD restore performed.

**Relevant concepts:** Logical volume management, online filesystems, safe changes, rollback protection.

**Technical review question:** How do you distinguish free disk space, free volume-group space and free filesystem space?

[Evidence and safety checks](../maintenance/lvm-root-expansion-2026-12-01.md)

## 2. Isolated Immich database and photo recovery

**Problem:** Scheduled backups alone could not prove data or application recoverability.

**Investigation:** Validated a native PostgreSQL backup with gzip and checksum checks, identified compatible Immich **v3.4.1** image and scoped an isolated Docker recovery environment.

**Decision:** Used separate Compose project, PostgreSQL, Valkey and internal network rather than attaching recovery tools to production storage. Chose ten representative original photos for checksum-backed verification.

**Implementation and proof:** Restored **419 MB PostgreSQL DB**, **85 public tables**, **eight extensions**, and **20,733 asset *records***. Physically recovered **ten** original photos; **10/10 filesystem** and **10/10 authenticated Immich API download** SHA-256 checks matched. Test containers stopped; production unaffected.

**Tradeoff/limit:** **20,733 is a database-record count**, not restored files. Entire library, videos, external library, boot SSD recovery and a second test remain unverified.

**Relevant concepts:** PostgreSQL recovery, Docker isolation, integrity hashes, application-level validation.

**Technical review question:** Why is authenticated API retrieval stronger recovery evidence than checking only the SQL restore exit status?

[Recovery case study](../troubleshooting/immich-disaster-recovery-2026-12-01.md) · [Runbook](immich-recovery-runbook.md)

## 3. Ansible health checks V1–V3

**Problem:** Ad hoc checks for storage, Docker, systemd, backup freshness and monitoring were difficult to interpret consistently. Later integration exposed SSH-agent, monitor naming and sudo-rs escalation issues.

**Investigation:** Compared ordinary SSH with Ansible authentication, investigated a false missing Pi-hole monitor caused by whitespace, and isolated a **12-second** privileged-task prompt timeout under Ubuntu 26.04.1 / sudo-rs 0.2.13.

**Decision:** Preserved earlier implementations, added a separate Python readiness-classification helper, and retained the working interactive sudo method rather than enabling passwordless sudo.

**Implementation and proof:** V2 reported **19 passing read-only tasks** and **ATTENTION** with 7 UP/1 UNKNOWN monitor. V3-compatible combined play also passed **19 tasks**, `changed=0 failed=0 unreachable=0` on December 8, while maintaining one password prompt. A separately configured 120-minute sudo cache was immediately verified, though its full duration was not time-tested.

**Tradeoff/limit:** ATTENTION is not READY; actual off-LAN client access and all classifier branches remain unverified. Longer sudo caching widens the privileged-session exposure window. Sanitized public source was published and independently verified on December 11.

**Relevant concepts:** Ansible, SSH agents, least privilege, observability, evidence-based readiness.

**Technical review question:** What can a clean Ansible recap prove, and what can it *not* prove about system health?

[V2 architecture](../automation/ansible-health-check-v2.md) · [V3 troubleshooting](../automation/ansible-health-check-v3.md)

## 4. Docker application update awareness

**Problem:** An early checker misidentified locally downloaded Immich v3.4.2 images as merely AVAILABLE, because local image identifiers were compared with unrelated registry digests.

**Investigation:** Inspected Docker's containerd snapshotter and OCI platform manifests, remote configuration digests, filesystem layers and the complete image configuration including Healthcheck metadata.

**Decision:** Model distinct **OK / AVAILABLE / STAGED / UNKNOWN / PROTECTED** states. Use registry metadata and SHA-256 validation to distinguish a local prepared image from an image actually running in a container.

**Implementation and proof:** Corrected the staged image result and observed transitions from **AVAILABLE → STAGED → OK** during a controlled upgrade. PostgreSQL and Valkey intentionally remain protected from app-level update checks.

**Tradeoff/limit:** Rolling-tag checks compare against configured references; they are not a universal release feed. Registry outage, authentication and timeout behavior still need controlled failure-path tests; automatic deployment is not enabled.

**Relevant concepts:** Docker/OCI manifests, digests, Python, error handling, safe updates.

**Technical review question:** Why can the digest of a registry configuration object differ from a local image identifier?

[Checker design](../automation/docker-application-update-checker.md) · [Digest investigation](../troubleshooting/docker-containerd-image-digest-comparison.md)

## 5. Automated Immich backup and retention

**Problem:** Protect photos across separate source and backup drives, avoid copying to an unmounted disk, and allow recovery of accidentally deleted originals.

**Investigation:** Verified actual mounts, source/destination consistency, backup service result and age-based directory cleanup. Inspected retained directories and tested sample recovery.

**Original decision (historical):** Use Sunday **03:00** rsync, a shared lock, independent backup drive and **30-day** deleted-file retention; later increased to 90 days and supplemented with daily copying (see December 13 section).

**Implementation and proof:** December 1 tested a single retained JPEG recovery with matching SHA-256. On **December 6**, actual scheduled backup automatically removed the old November 1 retention directory, preserved newer directories, and created a December 6 directory. All eight expiration verification gates were met.

**Tradeoff/limit (current):** Active retention is 90 days, but actual >90-day expiration hasn't been observed; controlled backup failure-path tests passed 17/17. Comprehensive full-library recovery remains untested.

**Relevant concepts:** rsync, systemd timers, mount validation, retention, recovery testing.

**Technical review question:** Why must a backup job verify the intended drive is mounted before beginning rsync?

[Backup/retention verification](../automation/immich-backup.md)

## 6. Uptime Kuma maintenance notifications

**Problem:** A running systemd timer does not prove that its job succeeded, and silent maintenance failures would be missed.

**Investigation:** Established three dedicated Push monitors for weekly full backup, daily PostgreSQL replication and patch-image preparation. Tested success, failure, DOWN/UP recovery and unreachable Push endpoints.

**Decision:** Use reusable Python notification handling via systemd `OnSuccess` and `OnFailure`, with secret Push URLs in root-only local configuration. Keep notification failure independent of the underlying backup job.

**Implementation and proof:** Controlled success/failure and recovery notifications passed. Genuine December 6 weekly backup and December 7 DB replication heartbeats were observed; eight permanent monitors present, **7 UP and 1 UNKNOWN** on December 8.

**Tradeoff/limit:** **Genuine December 9 scheduled patch-preparation heartbeat was verified**, completing the three maintenance heartbeat types. Monitoring runs on the same host it observes, so a complete host outage may silence its alerts.

**Relevant concepts:** systemd event handlers, push monitoring, operational failure modes, error isolation.

**Technical review question:** How do you avoid a failed notification service incorrectly marking a successful backup as failed?

[Notification architecture](../automation/immich-maintenance-notifications.md) · [Patch timestamp incident](../troubleshooting/immich-patch-backup-timestamp-2026-12-02.md)

---

## 7. Network Watchdog V2.1 — A real systemd deployment failure

**Problem:** V1 watched a Wi-Fi interface despite the machine migrating to wired Ethernet. V2 added interface discovery, link/gateway/internet/DNS/Tailscale checks and atomic persistent state. **17/17 V2 isolated tests passed**, but the first two actual scheduled deployments failed.

**Investigation:** The host network remained operational. The error occurred because systemd did **not** provide `HOME`, whereas the script used Bash strict undefined-variable checking. A passing interactive/mock test had not reproduced the scheduled service's environment.

**Decision and verified repair:** V2.1 uses a dedicated state directory instead of `HOME`, preserves previous rollback copies, passes targeted no-HOME tests and logged **HEALTHY — INITIAL** at 22:09:48 and **HEALTHY — UNCHANGED** at 22:14:58 on December 8. Overnight operation was verified December 9.

**Limitations:** The full 17-case suite was run on V2, not independently on V2.1; no automatic network recovery or production network interruption was enabled.

**Interview question:** Why might a Bash script succeed in an interactive terminal but fail from a systemd timer?

[Full incident report](../troubleshooting/network-watchdog-v21-2026-12-08.md) · [Implementation record](../automation/network-watchdog.md)

## 8. Isolated failure simulation and regression testing

**Problem:** A green normal operation does not prove a maintenance script fails safely.

**Verification:** The Docker registry checker passed **10/10 isolated tests** including timeouts, HTTP 503, UNKNOWN propagation and recovery; the Immich backup workflow passed **17/17 isolated tests** covering lock/mount/free-space checks, rsync errors, restart handling and completion marker integrity. Screenshot Review passed **11/11**, Network Watchdog V2 passed **17/17**, and Burst Review V2 passed **39/39** isolated tests.

**Total:** 94 isolated test cases across five workstreams. These were not all live production tests.

**Limitations:** Registry test did not include a full before/after image inventory; backup script does not independently verify source UUID; V2.1 watchdog was targeted-tested rather than completely rerun through all V2 mocks; Burst Review V2 nightly job remains pending.

**Interview question:** How do you simulate a missing backup mount safely without disconnecting a real production storage drive?

[Registry test record](../troubleshooting/docker-registry-failure-testing-2026-12-08.md) · [Backup test record](../automation/immich-backup-failure-tests-2026-12-08.md) · [Screenshot Review verification](../automation/screenshot-review-verification-2026-12-08.md)

## 9. Docker and Portainer Security Hardening — scoped risk reduction

**Problem:** The personal Ubuntu host's Docker and Portainer management surfaces needed a controlled security review and reduced unnecessary exposure.

**Investigation:** Inventoried all nine containers, checked privileged flags and Docker API listener exposure, audited IPv4/IPv6 firewall persistence and Portainer access/rollback readiness.

**Decision:** Preserve the HTTPS management surface on **9443** but remove unused port **8000**; pin the Portainer **2.45.5** image by exact digest, verify configuration backup and independent data volume, and preserve rollback containers/images through the controlled upgrade.

**Evidence:** At the December 9 **20:38 PST** verification, **10/10 scoped gates passed**, nine containers ran, eight Uptime Kuma monitors were UP, 19 Ansible tasks passed, no failed systemd services, and the unused port refused connection. Firewall rules persisted across reboot.

**Limits:** Docker socket permissions, TLS trust and independent post-reboot off-LAN testing remain security considerations. No penetration test or global hardening guarantee is implied.

**Technical interview question:** Why does removing Docker API TCP listeners not eliminate the security risk of mounting the Docker socket into another container?

[Security case study](../security/docker-security-hardening-2026-12-09.md) · [Original audit](../security/audit-2026-11-10.md)

## Architecture and verification boundaries

```text
Mac (Ansible controller)
       |
       | SSH / Tailscale
       v
Ubuntu Server — Docker services, systemd
       |-- Immich (server / machine learning / PostgreSQL / Valkey)
       |      |
       |      +-- Primary photo HDD
       |      +-- Independent backup HDD (weekly rsync + daily media copy + DB replication + 90-day retention)
       |-- Pi-hole, Uptime Kuma, Portainer, OpenGym
       |-- systemd jobs -> Python notification handler -> Uptime Kuma Push
       '-- Ansible read-only status -> Python readiness classification
```

A Lenovo M720q running TrueNAS SCALE has been installed and accessed through its UI, but **NAS drive expansion, pools and media migration are not deployed**. Future rack, network and compute designs are not part of this live production layout.

For current project statuses, see the [Project Status & Roadmap](PROJECT-STATUS.md). The approved six-file source publication package was published and independently verified December 11. Review the [Ansible playbook](../automation/ansible/homelab-health-check.yml), [Docker checker](../automation/python/docker-update-check.py) and [readiness checker](../automation/python/homelab-readiness.py).

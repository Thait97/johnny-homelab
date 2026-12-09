# Technical Case Studies

Six selected projects from a personally operated Linux homelab. Each entry links to deeper evidence and identifies the tested scope and untested limitations. These are **personal infrastructure projects**, not claims of enterprise production experience.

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

**Tradeoff/limit:** ATTENTION is not READY; actual off-LAN client access and all classifier branches remain unverified. Longer sudo caching widens the privileged-session exposure window. Sanitized public source is still awaiting publication.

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

**Decision:** Use a Sunday **03:00** rsync-based workflow, shared maintenance locking, separate independent backup drive and **30-day** deleted-file retention based on top-level retention-directory mtime.

**Implementation and proof:** December 1 tested a single retained JPEG recovery with matching SHA-256. On **December 6**, actual scheduled backup automatically removed the old November 1 retention directory, preserved newer directories, and created a December 6 directory. All eight expiration verification gates were met.

**Tradeoff/limit:** The 30-day policy is retained; 60-day extension is research only. Full-library restore and controlled backup-script failure-path tests remain separate work.

**Relevant concepts:** rsync, systemd timers, mount validation, retention, recovery testing.

**Technical review question:** Why must a backup job verify the intended drive is mounted before beginning rsync?

[Backup/retention verification](../automation/immich-backup.md)

## 6. Uptime Kuma maintenance notifications

**Problem:** A running systemd timer does not prove that its job succeeded, and silent maintenance failures would be missed.

**Investigation:** Established three dedicated Push monitors for weekly full backup, daily PostgreSQL replication and patch-image preparation. Tested success, failure, DOWN/UP recovery and unreachable Push endpoints.

**Decision:** Use reusable Python notification handling via systemd `OnSuccess` and `OnFailure`, with secret Push URLs in root-only local configuration. Keep notification failure independent of the underlying backup job.

**Implementation and proof:** Controlled success/failure and recovery notifications passed. Genuine December 6 weekly backup and December 7 DB replication heartbeats were observed; eight permanent monitors present, **7 UP and 1 UNKNOWN** on December 8.

**Tradeoff/limit:** Genuine scheduled patch-preparation heartbeat still awaits December 9 verification. Monitoring runs on the same host it observes, so a complete host outage may silence its alerts.

**Relevant concepts:** systemd event handlers, push monitoring, operational failure modes, error isolation.

**Technical review question:** How do you avoid a failed notification service incorrectly marking a successful backup as failed?

[Notification architecture](../automation/immich-maintenance-notifications.md) · [Patch timestamp incident](../troubleshooting/immich-patch-backup-timestamp-2026-12-02.md)

---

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
       |      +-- Independent backup HDD (weekly rsync + daily DB copy)
       |-- Pi-hole, Uptime Kuma, Portainer, OpenGym
       |-- systemd jobs -> Python notification handler -> Uptime Kuma Push
       '-- Ansible read-only status -> Python readiness classification
```

A Lenovo M720q running TrueNAS SCALE has been installed and accessed through its UI, but **NAS drive expansion, pools and media migration are not deployed**. Future rack, network and compute designs are not part of this live production layout.

For current project statuses, see the [Project Status & Roadmap](PROJECT-STATUS.md). Actual automation source files, unlike these documentation case studies, are not yet published in the repository.

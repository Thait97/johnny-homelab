# Immich Backup Automation

**Skills demonstrated:** Linux | Bash | rsync | systemd | Storage | Backup design | Verification

## December 27, 2026 — Genuine weekly backup and brief monitoring interruption

The December 27 scheduled Sunday backup began at **03:00 PST**, ended successfully at **03:31:57**, and intentionally stopped Immich during the final consistency sync before restoring service. Uptime Kuma recorded a timeout at **03:29:59** and recovery at **03:30:59**; separate container logs show startup at **03:31:24** and API initialization at **03:31:30**. **The apparently earlier monitoring recovery means exact application downtime cannot be derived from these timestamps.**

The backup's **90-day retention logic remained configured**. Inspected integrity batches showed no missing files; all ten monitors later returned UP. UFW logged blocked monitor-origin traffic in the maintenance window, but no OOM kill was indicated and no firewall/backup script changes were needed. Backup-aware Uptime Kuma maintenance handling is a **future idea, not implemented**; it must not hide genuine failures. [Incident investigation](../troubleshooting/immich-backup-timeout-2026-12-27.md).

## Current backup design — verified December 13, 2026

**#50 90-day retention: Completed December 13 (implemented December 11).** The genuine Sunday full-library backup ran **03:00:02–03:32:54 PST** successfully, with `-mtime +90` confirmed. November 8 and November 10 retained folders were preserved, a December 13 retention directory was created, the persistent completion timestamp recorded, and the safety validator passed. Prior isolated boundary tests passed. **No actual expiry of an age-eligible directory after >90 days has yet been observed.**

**#51 daily copy-only: Completed December 12 (implemented December 11).** Monday–Saturday **05:00 Pacific**, with actual December 12 scheduled apply run completed at **05:02:35 PST**, zero deletions across **three configured media directories**, and a previous controlled run proving successful file copying. The Sunday full backup remains intact. Neither the three-directory daily copy nor weekly Immich backup is evidence that all data elsewhere is protected.

**Layered protection:** independent native PostgreSQL backup replication, weekly rsync full-library synchronization, daily copy-only media files, 90-day deleted-original retention, mount validation/shared maintenance locks, persistent completion marker, and maintenance Uptime Kuma Push notifications for weekly backup/DB replication/patch preparation. The handoff does **not** verify a dedicated Push integration for the newer daily copy-only job.

**Outstanding wording-only follow-up:** `immich-weekly-backup.service` human-readable description still mentions 30 days; the actual active cleanup rule is **90 days**. A change to the service description requires separately authorized production maintenance.

**Historical context:** The previous 30-day policy and proposals for daily copying described below refer to the dates of those earlier investigations. Project #59's completed Dec 6 30-day expiration test remains valid history.

[December 13 layered backup diagram](../docs/backup-architecture-2026-12-13.md) · [Database backup replication](immich-database-replication.md) · [Backup failure-path tests](immich-backup-failure-tests-2026-12-08.md)

## Project Overview

I built an automated **weekly rsync-based Immich backup/synchronization workflow with retention and systemd scheduling**.

The goal is to synchronize my self-hosted Immich photo library to a separate physical drive, verify storage before copying data, retain deleted files for a recovery window, and make the workflow repeatable without relying on manual commands.

## Environment

Source:

```text
/mnt/photos/Immich
```

Destination:

```text
/mnt/immich-backup/Immich
```

The source and backup destination are on separate physical drives.

## Backup Script

```text
/usr/local/sbin/immich-weekly-backup.sh
```

The workflow includes:

- source mount verification
- backup mount verification
- free-space checks
- `rsync` synchronization
- deleted-file retention handling
- final synchronization
- service-health verification

## Why Mount Checks Matter

A mount-point directory can still exist even if the intended disk is not mounted.

I verify storage using:

```bash
lsblk
df -h
```

This reduces the risk of accidentally writing backup data into an ordinary directory on the OS filesystem when the intended backup disk is unavailable.

## Synchronization

```text
/mnt/photos/Immich
        |
        | rsync
        v
/mnt/immich-backup/Immich
```

`rsync` efficiently synchronizes changed data instead of blindly recreating every file on every run.

## systemd Scheduling

Service:

```text
immich-weekly-backup.service
```

Timer:

```text
immich-weekly-backup.timer
```

Current schedule:

```text
Sunday 03:00
```

Current deleted-file retention:

```text
30 days
```

The service defines what runs. The timer defines when it runs.

## November 10, 2026 — Additional Verified Checks

Before upgrading Immich to v3.4.0, I verified the November 8 scheduled backup; checked the destination disk UUID, backup-script safety checks, and gzip integrity of a PostgreSQL backup; and confirmed matching SHA-256 hashes on the primary and backup drives. A manually started weekly backup service returned `0/SUCCESS`. Rsync comparisons led to copying 266 missing files and three additional original PNG uploads. The final comparison found no remaining ordinary original-upload files pending transfer; only an `.immich` marker timestamp difference remained.

The full [dated verification report](immich-backup-verification-2026-11-10.md) records the evidence and its limitations. **No full disaster-recovery restore test has been completed.** The weekly schedule and 30-day retention remain unchanged.

## November 11–13, 2026 — Backup Coordination and Recovery Hardening

The existing Sunday 03:00 full backup was retained, including an initial online rsync pass, final offline consistency pass, Docker Compose stop/start handling, UUID/mount checks, a shared lock, deleted-file retention and post-backup container checks. The original script was backed up, then two error-recovery changes were made: error masking was removed from `docker compose start`, and the point at which the `Immich stopped` state is set was revised for shutdown-failure handling. Bash syntax validation succeeded; full failure-injection testing and an end-to-end restoration exercise remain **outstanding**.

The shared lock `/run/immich-weekly-backup.lock` now coordinates this job with [daily database replication](immich-database-replication.md) and the [Immich patch preparation workflow](immich-patch-preparation.md). The backup schedule and 30-day retention are unchanged.

## November 29–December 1, 2026 — Scheduled Backup Evidence

**November 29:** The Sunday **03:00** weekly backup completed successfully at **03:30:12** with the same **30-day deleted-file retention**.

**December 1:** The new [daily PostgreSQL replication](immich-database-replication.md) had a verified scheduled run from **03:30:04 to 03:31:33**, copying and validating a new daily backup as well as verifying existing copies.

Before manually upgrading Immich to v3.4.2, a fresh **117 MB compressed PostgreSQL recovery backup** was created and tested, and Compose configuration/environment files were preserved locally. The shared maintenance lock protected the update window. Related [December 1 maintenance evidence](../maintenance/ubuntu-docker-maintenance-2026-12-01.md) also records recovery backups of Uptime Kuma, Portainer, Pi-hole and OpenGym persistent data and the preserved rollback images.

**Limitations:** File integrity and successful scheduled jobs still do not demonstrate a complete disaster-recovery restore. Do not publish raw backups, `.env` files or auth data.

## December 1, 2026 — 30-Day Deleted-File Retention Configuration Verification

**Status: Configuration verified; automatic expiration not yet demonstrated.**

The November 29 weekly backup completed successfully and systemd reported `Result=success` and `ExecMainStatus=0`. The independent backup drive was verified mounted.

Read-only inspection of deleted-file retention storage identified:

| Item | Observed |
| --- | --- |
| Files retained | **7,513** |
| Retention storage size | **7.0 GB** |
| Dated retention directories | **6** |
| Directories currently eligible for expiration | **0** |
| Cleanup policy | Top-level retention-directory **modification time**, using `-mtime +30` |
| Individual photos' modification times | **Not used** as cleanup age criterion |

No retention directory qualified during this inspection, so the **30-day automatic deletion behavior has not actually been observed**. No files were manually deleted and no configuration was changed.

**Next scheduled checkpoint:** Sunday **December 6, 2026**, after the **03:00 Pacific** full backup. The working expectation is that the November 1 retention directory will expire while newer directories remain; the actual result depends on the directories' modification timestamps and `find`'s age-day rounding, so this is a **prediction, not proof**.

**Completion gate:** Review the scheduled backup result (`Result=success`, `ExecMainStatus=0`), inspect retention directories to verify an old eligible directory was automatically removed while newer ones remained, confirm Immich containers recovered healthy, and record the before/after retention evidence. Do not manually delete files to manufacture a passing result.

**Policy decision:** Keep **30 days** in production. A possible **60-day** retention window remains **research only**; no change is authorized.

## December 1, 2026 — Retained JPEG Recovery Test (9:57 PM PST)

**Evidence:** A single retained original JPEG was recovered into an **isolated temporary directory**, without altering the photo source, existing retention directories or backup policy. The recovered image was **1440 × 1920**, occupied **744 KB on disk**, and its **SHA-256 matched the original**. All four production Immich containers remained healthy.

This adds a **successful sample recovery gate** to the retention verification work (**7 of 8 gates satisfied**). The remaining gate is the *actual automatic* expiration of an eligible dated retention directory. The current storage inspection still shows **7,513 files / 7.0 GB** across **six** directories; no retention directory was eligible at the last read-only inspection. The next scheduled verification is **Sunday December 6 after 03:00 PST**. The November 1 directory should only expire if its actual top-level mtime satisfies `-mtime +30`.

**Keep 30 days** in production. The proposed 60-day window remains research-only. This single JPEG recovery is separate from the [isolated Immich database + ten-photo application restore](../troubleshooting/immich-disaster-recovery-2026-12-01.md); neither demonstrates automatic retention expiration or full-library recovery.

## December 2, 2026 — Persistent Completion Timestamp Repair

The scheduled December 2 Immich patch preparation was blocked because systemd did not expose the **November 29 successfully completed full backup's** execution timestamps. Backup prerequisites were **not bypassed**.

The backup completion time is now persisted through a separate recording mechanism, and the **known November 29 completion timestamp** was reconciled. The original configurations were backed up, while the existing full-backup script, drive checks, shared maintenance locking, Sunday **03:00 PST** schedule and **30-day deleted-file retention** were preserved.

**Not yet proved:** On **December 6**, verify the scheduled weekly backup automatically writes a new persistent completion timestamp and sends its actual [maintenance Push-monitor heartbeat](immich-maintenance-notifications.md). Separately verify automatic retention expiration in Project #59; existing sample recovery does not establish expiration. The [December 2 incident write-up](../troubleshooting/immich-patch-backup-timestamp-2026-12-02.md) keeps the failure history.

## December 6–7, 2026 — Automatic Retention Expiration Verified (Project #59 Completed)

**Scheduled backup date:** December 6, 2026. **Verified:** December 7. **All 8/8 configured retention acceptance gates passed.**

- The scheduled Sunday weekly full-library backup completed successfully.
- Existing photo and independent backup mounts were confirmed correct.
- The dated **November 1 retention directory automatically expired**.
- Newer retention directories remained available and a **December 6 retention directory** was created.
- This is **observed scheduled expiration**, not merely a `find -mtime +30` configuration review.
- The earlier December 1 isolated JPEG recovery and matching SHA-256 are retained as separate recovery evidence.
- The **30-day retention policy remains unchanged**. Extension to 60 days continues as research, not a deployment.

**Backup completion timestamp repair validated:** The December 6 scheduled job started at **03:00:02 PST**, ended **03:22:15 PST**, and recorded the matching persistent successful-completion timestamp. The patch backup-prerequisite checker subsequently returned **exit 0**, and both database and full-library backup freshness passed.

The repair makes backup freshness available to the patch updater after systemd clears its transient execution metadata; it **does not prove the December 9 patch updater has completed a scheduled execution**.

**Maintenance heartbeat:** A **genuine successful weekly backup Push event** was verified in Uptime Kuma. [Notification verification](immich-maintenance-notifications.md). Future backups remain subject to routine monitoring and independent restore tests.

## Testing and Verification

I manually tested the workflow before relying on the schedule, and the first scheduled run also completed successfully.

Useful checks include:

```bash
lsblk
df -h
systemctl status immich-weekly-backup.timer
systemctl status immich-weekly-backup.service
journalctl -u immich-weekly-backup.service
```

A configured timer is not enough by itself; the source drive, backup drive, synchronization, service result, and logs all need verification.

## Failure Scenarios Considered

### Backup Drive Missing

The workflow should not continue normally when the intended destination disk is not mounted.

### Source Drive Missing

The workflow should not treat an empty mount-point directory as valid source data.

### Low Free Space

Available capacity is checked before a large synchronization.

### Service Failure

systemd and `journalctl` provide a consistent place to inspect failed runs.

## Peer Review and Future Improvements

After getting peer feedback from a friend with homelab/IT experience, I reviewed the backup strategy and identified possible future improvements:

- keep the existing Sunday 03:00 weekly rsync-based workflow
- consider a daily copy-only `rsync` later
- increase deleted-file retention from 30 days toward approximately 60–90 days
- periodically test restores rather than assuming synchronized data is recoverable

I chose to keep the current weekly schedule and 30-day retention for now, with **60 days** as the preferred next retention target.

The implementation and troubleshooting are my own; the outside feedback was advisory and helped me review the design more critically.

## What I Learned

### Automation Needs Safety Checks

Reliable automation validates the environment before doing work.

### A Directory Is Not the Same as a Mounted Disk

A path existing does not prove that the storage device behind it is mounted.

### Backups Need Recoverability Testing

Successful synchronization is useful evidence, but periodic restore testing is a future improvement so validation includes recoverability.

### Peer Review Improves Design

Outside review helped identify retention, synchronization frequency, and restore validation as areas worth revisiting without changing implementation ownership.

## Result

The current implementation is a Sunday 03:00 **rsync-based backup/synchronization workflow** with mount checks, storage validation, systemd scheduling, logging, and 30-day deleted-file retention.

Future improvements remain clearly separate from the deployed design: a longer retention window, optional daily copy-only synchronization, and periodic restore testing.

## December 8 — Backup Failure-Path Testing Complete (#9)

The backup safety and recovery harness passed **17/17 isolated tests**: six prerequisite cases, five failure/recovery cases and six completion-marker cases. Checks covered concurrency locking, source/destination mounts, **destination** drive UUID validation, free-space limits, rsync errors, container restart/health recovery and marker integrity. Production script, marker, retention and original backups were unchanged. **Remaining hardening opportunity:** independent validation of the **source-drive UUID** is not yet implemented.

[Detailed test record](immich-backup-failure-tests-2026-12-08.md)

## December 9 Evening — Longer Retention and Daily Backup Research (#50 and #51)

### Project #50 — December 9 planning snapshot (superseded December 13)

**Status: In Progress — paused.** Current production deleted-file retention is **30 days**, unchanged. A read-only capacity review recorded:

| Measure | Recorded |
| --- | ---: |
| Current retention storage | 5.5 GiB |
| Retained files | 3,337 |
| Dated retention directories | 6 |
| Projected storage at 90 days | 16.5 GiB |
| Estimated additional capacity | 11 GiB |
| Available independent backup space | 769 GiB |

The **16.5 GiB** estimate assumes similar future retention volume; it is a **projection**, not a measurement of 90-day operation. The user approved a **90-day target subject to isolated expiration testing and preservation of all backups**. No production retention setting was changed. Next: controlled test of age-based expiry/recovery behavior, then separately approve/verify any deployment.

### Project #51 — December 9 assessment snapshot (superseded December 12)

**Status: In Progress — paused.** Proposed daily copy-only protection would preserve the Sunday full backup, avoid deleting or overwriting existing backups, validate both storage mounts and coordinate with the shared maintenance lock. An estimated **201 GiB outside the currently backed-up Immich directory** needs an independent coverage inventory before designing capacity or scope.

No daily photo copy job or timer has been deployed. A ~24-hour copy recovery-point goal is **conditional** on completing and successfully running a future implementation; it is not an achieved recovery objective. Isolated tests, a production dry run and user authorization would be prerequisites.


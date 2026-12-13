# Immich PostgreSQL Backup Replication — November 11–13, 2026

**Status:** Implemented, tested through systemd, and **scheduled run verified December 1, 2026**. Ongoing checks and a full restore test remain open.

## December 13 — Complementary media backup layers

Native PostgreSQL backup replication is **separate from** the Sunday full-photo synchronization and the Monday–Saturday daily copy-only media protection added December 11. The December 13 Roadmap handoff reports the native database backup verified but does not supply a fresh scheduled replication timestamp; the genuine December 7 archive-integrity/notification evidence remains historical proof. A photo copy is **not** a database-consistent recovery snapshot.

[Backup architecture](../docs/backup-architecture-2026-12-13.md).

## Goal

Replicate Immich's daily PostgreSQL backup files from the primary photo drive to an independent physical backup drive without changing Immich's database or replacing the weekly full-library backup.

Source: `/mnt/photos/Immich`  
Destination: `/mnt/immich-backup/Immich`

Immich normally creates its daily database backup around **02:00**. Replication runs at **03:30** local Pacific time.

## Implementation

Script: `/usr/local/sbin/immich-db-replicate.sh`

1. Acquire shared lock `/run/immich-weekly-backup.lock`.
2. Verify both drives by UUID and ensure required directories exist.
3. Consider database-backup files older than 30 minutes.
4. Test compressed-file integrity with `gzip -t`.
5. Verify any existing backup copies.
6. Transfer new backups to a **temporary destination filename**.
7. Compare destination contents with the source.
8. Test the copied gzip archive.
9. Rename the verified temporary file to its final name on the destination filesystem.
10. Log success or failure.

The script does not intentionally delete historical backup files, restart Immich, or edit the PostgreSQL database.

### Why temporary files matter

An early version wrote directly to the final filename. An interrupted transfer could therefore leave a partial copy that looked complete on subsequent runs. The revised design transfers, checks, then renames locally. This improves safe retries and prevents partially copied files from appearing under their final names.

## Verified testing

Replicated the November 13 compressed database backup:

```text
immich-db-backup-20261113T020000-v3.4.1-pg14.19.sql.gz
```

Existing backups were verified on both disks. The backup checker confirmed the November 13 backup present and valid on both. The systemd service run returned:

```text
Result=success
ExecMainStatus=0
PASS: Database replication completed
```

## Timer

```text
/etc/systemd/system/immich-db-replicate.service
/etc/systemd/system/immich-db-replicate.timer
```

- Daily at **03:30** Pacific local time.
- `Type=oneshot`, root, required mount paths, 30-minute timeout, journal logging and persistent timer behavior.
- Timer enabled and active after the controlled November 13 reboot.

## December 1, 2026 — First Documented Successful Scheduled Execution

The daily **03:30** timer was observed running unattended:

```text
Scheduled start: 03:30:04 PST
Completed:      03:31:33 PST
Outcome:        SUCCESS
```

The newly created December 1 PostgreSQL backup was replicated and verified on the backup drive; existing backup copies were also checked. This **closes the original first-scheduled-run verification milestone**. The workflow remains an ongoing scheduled operation rather than an end-to-end database restore.

Next: Review a later day's scheduled logs periodically, and improve protection against reading a source file that has not completely finished being written.

## December 7, 2026 — Later Scheduled Replication and Genuine Notification Verified

The real scheduled database replication completed at **03:31:37 PST**. Existing backup files were checked, the native PostgreSQL backup integrity check **passed**, the daily timer remained active, and its **genuine scheduled Uptime Kuma success notification was delivered**.

Project #6 remains **Completed** as an existing operational automation. This is later routine verification, not a second newly completed project or a full database recovery test. The independent [maintenance notification project](immich-maintenance-notifications.md) is still pending the December 9 scheduled patch job heartbeat.

## Limitations

Thirty-minute file age and `gzip -t` do not absolutely establish that a source file is finished being written. More robust completion detection is a future hardening task. Matching copies and valid compressed archives do **not** constitute a full PostgreSQL restore test.

## Relationship to other maintenance

The shared backup lock coordinates daily DB replication, Sunday full-library backup, and Wednesday patch-image preparation. This is separate from the existing Sunday 03:00 weekly backup with **30-day deletion retention**.

**Skills:** systemd, shell scripting, file locks, UUID checks, integrity testing, safe retries, temporary-file/atomic-rename patterns, backup design.

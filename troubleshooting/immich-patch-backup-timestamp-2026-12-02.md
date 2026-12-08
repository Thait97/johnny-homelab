# Immich Patch Preparation Blocked by Missing Weekly Backup Timestamp — December 2, 2026

**Project:** #7 — Immich patch-only preparation
**Status:** Root cause fixed and manual dry-run passed; **scheduled execution still pending verification**.
**Incident date:** December 2, 2026, 04:00 PST; latest handoff observation 20:10 PST.

## Incident

The scheduled Wednesday patch-image preparation failed when its backup precondition checker could not obtain a weekly-backup completion timestamp from systemd. The November 29 full-library backup had **actually succeeded**, but the necessary systemd execution timestamp fields were empty. The updater **failed closed**: it did not skip backup verification, download images or deploy Immich.

This is an important protective behavior, not an image-updater success. At 20:10 PST the only failed systemd unit was the **historical December 2** `immich-patch-updater.service` failure. A later successful manual dry run does not clear that recorded scheduled failure by itself.

## Root cause and controlled repair

- Identified missing systemd execution timestamps as the backup freshness validation problem.
- Implemented **persistent weekly backup completion recording** instead of relying solely on empty systemd execution properties.
- Reconciled the **verified November 29 completion time**.
- Backed up original configurations before editing.
- Preserved the full-backup script, mount checks, backup safety logic, Sunday schedule, shared maintenance coordination and **30-day deleted-file retention policy**.
- Verified fresh database-backup integrity and full-library backup freshness.

No backup validation requirement was bypassed.

## Manual retest (December 2)

| Check | Result |
| --- | --- |
| Patch detection dry run | **PASS**, exit 0 |
| Eligible newer patch | None detected |
| Images downloaded | None |
| Immich containers changed | None |
| Production Immich | **v3.4.2** |
| Automatic deployment | Disabled |

**Interpretation:** A successful no-update dry run validates current checker behavior under the test conditions, **not** a successful actual scheduled image preparation.

## December 6–7, 2026 — Persistent Timestamp Repair Proved

The Sunday December 6 scheduled weekly backup started at **03:00:02 PST**, finished successfully at **03:22:15 PST**, and stored a persistent completion timestamp matching that actual finish time. The backup-prerequisite checker returned **0**, and native database/full-library backup freshness checks passed.

The original December 2 updater failure remains an important historical root-cause example. During December 7's controlled kernel reboot, systemd's previous failed state cleared; this only establishes a cleared unit state. It **does not prove** successful scheduled patch image preparation.

The remaining check is the **December 9 04:00 PST scheduled updater**: verify service success, safe backup prerequisites, patch selection/preparation, genuine maintenance Push notification, and no automated application deployment.


## Completion gates

- **December 6, 03:00 PST:** Confirm next scheduled weekly full backup automatically writes a persistent completion timestamp; check service exit and mounts.
- **December 9, 04:00 PST:** Observe the scheduled patch-preparation service and verify correct backup freshness validation, exit status and absence of automatic Immich deployment.
- Distinguish a valid **no-update** result (no eligible patch) from an **eligible-patch image pull**. Do not claim an image was downloaded unless the scheduled logs establish it.
- Retain December 2 failed-unit evidence rather than silently erasing the incident.

**Portfolio skills:** systemd timer diagnosis, defensive preconditions, fail-closed automation, persistent status recording, safe change control, log-driven validation.

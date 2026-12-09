# Immich Patch-Only Image Preparation — November 11–13, 2026

**Status:** Implemented and dry-run/systemd tested; timer enabled. **First actual scheduled image preparation not yet observed. Automatic Immich deployment intentionally disabled.**

## Purpose and policy

Detect official, stable Immich patch versions in the currently pinned major/minor series, validate backup/storage prerequisites, and prepare container images for a later **manual deployment**.

| Candidate relative to v3.4.1 | Policy |
| --- | --- |
| v3.4.2 or v3.4.10 | Eligible patch |
| v3.5.0 | Blocked minor upgrade |
| v4.0.0 | Blocked major upgrade |
| v3.4.0 | Blocked downgrade |
| v3.4.1 or prerelease | Blocked |

The system also checks for official published stable releases and refuses to proceed if safety conditions fail. PostgreSQL/Valkey are **never automatically upgraded**.

## Components

```text
/usr/local/lib/immich-updater/
  updater.sh
  check_patch.py
  check_backup.py
  download_images.sh
  verify_images.sh
```

- `check_patch.py`: stable patch release eligibility.
- `check_backup.py`: source/backup mount, backup freshness and storage checks.
- `download_images.sh`: prepares Immich server and machine-learning images using a localhost Tinyproxy workflow.
- `verify_images.sh`: verifies prepared image presence and compatibility.
- `updater.sh`: orchestration and safeguards.

A shared maintenance lock `/run/immich-weekly-backup.lock` is used to coordinate this with full-library backup and daily database replication.

## Testing evidence

- Bash/Python syntax validation.
- Positive and negative simulated patch-version cases: newer patches, downgrade, same version, major/minor changes and prereleases.
- Simulated download success followed by simulated image-verification failure; orchestration stopped safely.
- A controlled simulation was adjusted after an initial test depended on an image that was not present locally.
- Dry-run testing did not deploy or restart containers.
- A systemd test with image preparation **disabled** confirmed lock acquisition, correct drives, recent database backup, valid full backup, free space and patch detection.

These checks establish the safety logic and service invocation under test conditions; they **do not prove a real scheduled image pull has succeeded**.

## systemd scheduling

```text
/etc/systemd/system/immich-patch-updater.service
/etc/systemd/system/immich-patch-updater.timer
```

- Every **Wednesday at 04:00** in the server's local Pacific timezone (PST/PDT).
- `Type=oneshot`, root execution, `IMMICH_PREPARE_IMAGES=1`.
- Depends on Docker and Tinyproxy; 45-minute timeout; journal logging.
- Enabled and active even after the November 13 reboot.

**Safeguard:** The timer prepares images only; the decision to deploy updates and migrate application data remains manual.

## December 1, 2026 — Boundary Between Image Preparation and Deployment

Previously staged Immich **v3.4.2** server and machine-learning images were **manually deployed** after verifying mounts, backups and a fresh PostgreSQL recovery archive. The local API confirmed v3.4.2 and all four Immich containers became healthy; PostgreSQL and Valkey were not upgraded.

This confirms a **manual deployment** and prepared images, **not** a successful unattended Wednesday patch-preparation job. The `immich-patch-updater.timer` journal must still be examined for evidence of an actual scheduled image-download/verification execution. The updater must continue to prevent automatic application deployment.

## December 2, 2026 — Failed Scheduled Execution and Persistent Backup Timestamp Repair

**Status: Pending Verification.** The Wednesday **04:00 PST scheduled updater failed** when the backup freshness checker could not read a weekly-backup completion time from systemd's execution timestamp fields. The **November 29 backup was successful**, but these fields were empty. The updater **correctly refused to bypass the backup prerequisite** and did not pull images or deploy Immich.

A persistent weekly-backup completion timestamp was implemented; the known November 29 timestamp was reconciled. Original configuration backups and existing 30-day retention, locks, backup safety checks and schedules were preserved. Database and full-backup freshness checks passed.

A **manual patch-detection dry run** then passed with **exit 0**, no newer eligible patch, no image download, no container modifications and production Immich still **v3.4.2**. Automatic deployment remained disabled. At **20:10 PST** the historical failed `immich-patch-updater.service` was the only failed systemd service.

**Still open:** On **December 6 at 03:00 PST**, verify a genuinely scheduled weekly backup persists its completion timestamp; on **December 9 at 04:00 PST**, verify the scheduled patch job, distinguish successful no-update from actual image preparation and confirm no automatic deployment. A dry run does **not** qualify as scheduled-run success.

See [incident/root-cause report](../troubleshooting/immich-patch-backup-timestamp-2026-12-02.md) and [maintenance notification integrations](immich-maintenance-notifications.md).

## December 6–7, 2026 — Persistent Timestamp Repair Validated

**Project #7 stays Pending Verification.** The **December 6 Sunday full backup** ran from **03:00:02 to 03:22:15 PST**, and successfully recorded a persistent completion timestamp matching its actual successful end time. The backup prerequisite checker returned **exit status 0**, and native database backup freshness and full photo-library backup freshness both passed.

The December 2 scheduled updater failure remains in [incident history](../troubleshooting/immich-patch-backup-timestamp-2026-12-02.md). The reboot subsequently cleared the failed systemd state, but **clearing a failure record does not demonstrate a repaired scheduled updater execution**.

**Remaining acceptance gate:** After the **December 9 04:00 PST** scheduled job, verify actual updater service result/exit status, backup prerequisites, patch selection, any image preparation, genuine [patch Push heartbeat](immich-maintenance-notifications.md), and **no automatic production deployment**. A successful **no-eligible-patch** scheduled run is distinct from an actual image pull.

Production Immich remained **v3.4.2** in the December 7 snapshot.

## Future validation

Observe the first real Wednesday execution, verify that the expected patch was selected, verify actual image download and checksum/version outcomes, inspect journal logs, and add failure/patch notifications. Review any skipped runs and image cache behavior.

**Skills:** Bash/Python orchestration, semantic-version policy, official release checks, localhost proxy, GHCR troubleshooting, fail-closed handling, concurrency locking, safe automation.

## December 9 — Successful Actual Scheduled Patch Preparation (#7 Completed)

The real **04:00 PST Wednesday scheduled execution** completed successfully. Native PostgreSQL and full-library backup prerequisites passed, the repaired persistent weekly-backup completion timestamp was accepted, and current production Immich **v3.4.2** was verified. No newer eligible stable patch existed; **no image was downloaded**, no application deployed and no containers restarted. A valid **no-update** result satisfied the outstanding scheduled-run gate.

The **December 2 failed-closed job**, subsequent timestamp repair and December 6 persistence verification remain part of the historical timeline. [Maintenance Push heartbeat](immich-maintenance-notifications.md) from this real execution was also verified.


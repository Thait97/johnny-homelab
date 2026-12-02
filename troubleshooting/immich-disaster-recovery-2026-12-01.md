# Isolated Immich Disaster-Recovery Exercise — December 1, 2026

**Project:** #8 — Immich Full Disaster-Recovery Restore (original register name)  
**Status:** **Completed for its original representative DB + media recovery acceptance criterion**  
**Verified:** Approximately 10:37 PM PST; isolated containers stopped around 10:38 PM  
**Critical scope limitation:** **Not a full-library restoration.** Only **ten managed original image files** were physically recovered and tested.

## Recovery objectives and evidence

The original project completion criterion was to restore the PostgreSQL database and representative original assets without touching production storage. This exercise demonstrated that criterion using an **independent Docker recovery environment** and authenticated application-level retrieval.

### Backup selected

| Property | Recorded value |
| --- | --- |
| Backup timestamp | December 1, 2026, **02:00 AM PST** |
| Immich version represented by backup | **v3.4.1** |
| PostgreSQL version | **14.19** |
| Compressed native backup | **118 MiB** |
| Gzip integrity | PASS |
| SHA-256 | Recorded and verified locally (not published here) |

The restore used a **compatible Immich v3.4.1** server rather than the production v3.4.2 instance.

## Strict isolation

- Independent Docker Compose **project**, PostgreSQL and Valkey.
- Dedicated internal Docker network.
- Immich Server **v3.4.1** with an API-only worker configuration.
- No production source/backup storage mounts and **no reused production database password**.
- Separate recovery credentials and paths.
- No automatically restarting test containers.
- No machine-learning container deployed; unnecessary for this representative test.

No copied secrets, environment files or private raw recovery configuration are included in GitHub.

## Verified PostgreSQL restore

SQL restore used transaction protection and error checking. The isolated DB was verified with:

| Check | Restored value |
| --- | ---: |
| Database size | **419 MB** |
| Public tables | **85** |
| PostgreSQL extensions | **8** |
| Image **records** | **13,807** |
| Video **records** | **6,926** |
| Total asset **records** | **20,733** |

Vector and VectorChord extensions restored successfully. **These 20,733 records are database entries, not 20,733 physically restored media files.**

## Representative media restore

- Selected **10 managed image database records** and recovered **10 matching original image files**.
- Total file bytes physically recovered: **14,639,204**.
- Preserved expected original media directory structure.
- **10/10 filesystem SHA-256** comparisons matched the recovery manifest.

### Application-level test

1. Isolated Immich Server started and its **internal API responded**.
2. Internal web request returned **HTTP 200**.
3. Authentication of a recovered account succeeded.
4. All **10** originals were retrieved using the **authenticated isolated Immich API**.
5. **10/10 download SHA-256** comparisons matched the recovery manifest.

This establishes representative **database-to-application-to-original-file** recoverability, not merely archive integrity or a valid SQL dump.

## Troubleshooting during exercise

- Publishing host TCP port **2284** did not succeed on the intended isolated network; the isolation policy was **not weakened** to force browser access.
- Used internal container API requests for verification instead.
- Resolved Python interactive-input issues by moving checks to a standalone verification script.

## Shutdown and production safety

At approximately **10:38 PM** all **three isolated recovery containers** were stopped. Recovery configuration/evidence were preserved under the isolated test directory (approximately **1.2 GiB**). Production remained unaffected:

- **Nine** production Docker containers running.
- **Eight of eight** configured Docker health checks passed.
- All **four** production Immich containers healthy.
- Production Immich version remained **v3.4.2**.
- No production Immich mounts, DB or configuration were modified.

The next complete Ansible health-check run, at approximately 10:40 PM PST, showed **ok=14 changed=0 unreachable=0 failed=0**, root **49%** used and no pending APT/Docker application updates.

## Explicit outstanding disaster-recovery scope

The following **have not been proven**:

- Entire photo library restore.
- Video file recovery or replay.
- External-library recovery.
- Host/browser access via port 2284.
- Full boot SSD/system restore.
- A second independent repeat of the recovery procedure.
- Synchronization of the 02:00 database backup with the **different recovery point** represented by the weekly media backup.

These are future expansion/verification activities. **Do not claim full-library recovery or that all 20,733 files were restored.**

## Repeatable procedure

See [Isolated Immich Recovery Runbook](../docs/immich-recovery-runbook.md). The original verified project scope is complete; expanded recovery coverage can be tracked as a distinct follow-up if approved.

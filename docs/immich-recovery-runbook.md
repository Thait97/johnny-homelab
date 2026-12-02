# Immich Isolated Database + Representative Media Recovery Runbook

**Validated once:** December 1, 2026  
**Reference:** [December 1 disaster-recovery case study](../troubleshooting/immich-disaster-recovery-2026-12-01.md)  
**Safety class:** Controlled, isolated recovery; **not** a script to run against production.

## Purpose and completion gate

Prove that a **compatible Immich PostgreSQL backup** can be restored into a separate recovery environment, that original assets can be matched to database records, and that representative media can be retrieved through authenticated Immich APIs with matching SHA-256 hashes.

On December 1, the process was demonstrated with a 118 MiB native PostgreSQL backup from **02:00 PST** (Immich **v3.4.1**, PostgreSQL **14.19**) and **ten original JPEG/photo files**, with 10/10 original and downloaded checksums matching.

This is **representative recovery**, not a full media-library restore.

## Preconditions — stop if any fail

- [ ] User approves a controlled recovery test and selects an isolated destination.
- [ ] Read-only checks confirm production source and backup drives are correctly mounted and normal backups succeed.
- [ ] A valid copy of the DB backup exists; verify gzip integrity and its SHA-256 locally.
- [ ] Compatible Immich Server and database container image versions are available.
- [ ] New isolated recovery directory, Compose project, internal network and credentials selected.
- [ ] Recovery configuration **must not mount production photo directories, production Docker volumes or production database**.
- [ ] Recovery containers have **no auto-restart** and do not publish public-facing services.
- [ ] Disk space is sufficient for recovery data. Production backup sources remain untouched.
- [ ] No maintenance/backup job is executing concurrently in a conflicting way.

**If a step unexpectedly references production media paths or databases, stop.**

## Verified step-by-step workflow

1. **Select backup:** Identify a dated native Immich database backup and record Immich/PostgreSQL compatibility, gzip result and SHA-256 (keep sensitive paths/hashes local as appropriate).
2. **Prepare isolated files:** Create a new recovery-only directory with separate PostgreSQL data, recovered media, logs and check manifests. Avoid copying production configuration files verbatim.
3. **Prepare isolated Docker network:** Use a dedicated internal network, not the production network; create a uniquely named Compose project.
4. **Start isolated PostgreSQL:** Use dedicated credentials and database; verify only the new recovery database is addressable.
5. **Restore SQL:** Use transaction protection and stop-on-error SQL behavior; treat any nonzero exit status as failure.
6. **Verify recovered schema:** Check table/extension availability, basic queryability and relevant asset metadata counts.
7. **Recover representative media:** Select managed-asset records and restore matching originals into their expected relative storage tree. Do not change production source paths.
8. **Generate integrity manifest:** Record SHA-256 of each recovery original and compare with its expected/source checksum.
9. **Start independent Valkey and compatible Immich Server:** Use API-only worker configuration if appropriate, no machine learning if not needed.
10. **Verify isolated application:** Test the internal API and internal web endpoint; verify authentication using the recovered account in the isolated environment.
11. **Download representative originals through authenticated isolated API:** Compare each downloaded SHA-256 with the recovery manifest.
12. **Record success and limits:** Number of DB records versus number of physically restored files; checksums, app version, DB errors, and any missing functions.
13. **Shut down only the isolated recovery containers:** Avoid global Docker stop/prune operations. Keep sanitized logs and manifests while preserving credentials outside GitHub.
14. **Verify production:** Confirm expected production containers, storage mounts and service checks remain healthy.

### Known troubleshooting from the actual exercise

- A host-port bind to **2284** could not be used; the test retained internal network isolation and verified the API **inside the Docker network** instead. External browser access was **not verified**.
- Python interactive-input problems were corrected by using a standalone verification script.

## December 1 example acceptance record

| Check | Verified |
| --- | --- |
| SQL restore with error checks | PASS |
| 85 public tables and 8 extensions | PASS |
| 20,733 DB asset records | PASS |
| Ten recovered original photo files | 10/10 SHA-256 PASS |
| Authenticated isolated Immich retrieval | 10/10 SHA-256 PASS |
| Production containers unaffected | 9 running / 8 health checks PASS |
| Isolated recovery environment stopped | 3/3 containers stopped |

**Important:** 20,733 asset **records** are not evidence that every media file was restored. Missing: full-library photos/videos/external-library coverage, independent second exercise, and boot-disk disaster recovery.

## Future hardening

- Repeat the test independently with a second backup, time/date and random sample.
- Define recovery point/time objectives; confirm consistent pairing of database and photo backups created at different times.
- Test video and external-library asset restoration.
- Develop separate full-host/boot-SSD restoration and safe recovery environment teardown procedures.
- Keep the detailed operating script, credentials and any actual recovered media outside the public repository.

**Data safety:** Never commit `.env` files, secrets, raw PostgreSQL dumps, actual recovery photos, host credentials or sensitive local manifests.

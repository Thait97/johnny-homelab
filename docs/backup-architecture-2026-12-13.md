# Immich Backup Architecture — Verified December 13, 2026

**Scope:** Personal Ubuntu/Immich production homelab. This describes verified operator-supplied evidence, **not a new live inspection**. Retain the separate historical [30-day expiration milestone](../automation/immich-backup.md) (Project #59).

## Recovery and protection design

```text
                        Ubuntu + Immich
                              |
                     Primary photo HDD
                              |
             +----------------+-------------------+
             |                                    |
   Weekly full-library sync             Daily copy-only media
   Sunday 03:00 Pacific                 Mon–Sat 05:00 Pacific
   mount/safety/lock checks             mount/lock/safe-copy checks
   + persistent completion marker       no deletion or overwriting
             |                                    |
             +----------------+-------------------+
                              |
                     Independent backup HDD
                              |
                Deleted-original retention
                  90-day policy (-mtime +90)

   Native PostgreSQL database backup
                       |
            Independent daily replication
            archive/integrity verification

   systemd OnSuccess / OnFailure handlers
                       |
           Uptime Kuma maintenance Push
           (weekly, DB replication, patch)
```

## Four complementary layers

| Layer | Schedule | Purpose | Verification and limit |
| --- | --- | --- | --- |
| Weekly full-library rsync | Sunday **03:00 Pacific** | Synchronizes the configured Immich photo directory and checks source/destination mounts, consistency and service recovery. | **Dec 13: 03:00:02–03:32:54 PST successful**; persistent backup completion timestamp and safety validator confirmed. |
| Daily copy-only media protection | **Monday–Saturday 05:00 Pacific** | Copies selected new media into configured protection paths without deletion or overwriting. | **Dec 12: genuine 05:00 scheduled apply run finished at 05:02:35**, zero deletions across **three configured media directories**. Earlier controlled execution verified copying. **Does not imply all other data outside those directories is protected.** |
| Native database replication | Daily scheduled maintenance | Replicates native PostgreSQL backup archives independently of the photo-file copy cadence. | Genuine scheduled archive integrity and Push notification previously verified (Dec 7). **A database copy is not automatically a full recoverable application**; representative isolated DB/photo restore was tested separately. |
| Deleted-file retention | During weekly backup | Retains eligible deleted originals within the backup area. | **90-day rule implemented Dec 11 and verified Dec 13** as `-mtime +90`; Nov 8/Nov 10 retained folders survived and Dec 13 folder created. **Actual deletion after >90 days has not yet been observed.** |

## December 13 verification — Projects #50 and #51

**#50 — 90-day automatic retention: Completed December 13 (implemented December 11).** The Sunday job successfully ran with `-mtime +90`. Two older folders that would have exceeded the previous 30-day policy were preserved. The new dated retention folder and persistent successful-backup timestamp were observed. Earlier isolated retention-boundary tests passed. This proves **policy application and preservation**, not an eventual scheduled expiration after 90 days.

**#51 — daily copy-only backup: Completed December 12 (implemented December 11).** The real scheduled **05:00 PST** apply-mode run completed by **05:02:35 PST**, with **zero file deletions** across the three configured media directories; earlier controlled testing verified actual file copying. This is complementary to—not a replacement for—the Sunday full sync or separate PostgreSQL replication.

**Historical #59:** The December 6 actual 30-day expiration test remains a legitimately completed historical milestone. It does not describe the **current** policy.

## Failure handling, observability and limits

- Weekly backup uses mount validation and a shared maintenance lock; prior isolated safety/failure-path tests passed **17/17**. The production script **does not independently verify source photo-drive UUID**, a separate improvement opportunity.
- A persistent success timestamp is required by patch-preparation backup freshness checks. This avoids depending solely on transient systemd execution timestamp properties.
- Three dedicated Uptime Kuma Push integrations report maintenance success/failure for full backups, daily PostgreSQL replication and patch preparation. All three genuine scheduled heartbeat types were verified in previous maintenance exercises. A complete host outage can affect same-host notification delivery.
- **Documentation follow-up:** The weekly systemd service description still mentions **30 days**. That is a stale human-readable service description, **not evidence** that the active `-mtime +90` cleanup configuration is wrong.
- The December 12 iPhone upload interruption was resolved by reconnecting **Tailscale**; all **915 selected assets** subsequently backed up, zero remained. No Ubuntu production change was needed.
- A local firewall configuration audit passed December 11; **independent external exposure testing remains outstanding**.
- The December 13 snapshot reported four healthy Immich containers, photo drive **35%**, backup drive **12%**, verified DB and full backup, and persistent completion recording. **One unrelated systemd service, `fwupd-refresh.service`, was failed** and still requires investigation. Do not imply all systemd services were healthy.
- A weekly sync plus a daily copy-only layer is **not continuous or instantaneous protection**, nor proof of comprehensive external-library, full-host or full-disk disaster recovery.

## Further evidence

- [Weekly backup, retention and daily copy documentation](../automation/immich-backup.md)
- [Daily database replication](../automation/immich-database-replication.md)
- [Maintenance notification architecture](../automation/immich-maintenance-notifications.md)
- [Representative isolated Immich recovery case study](../troubleshooting/immich-disaster-recovery-2026-12-01.md)
- [Isolated backup failure testing](../automation/immich-backup-failure-tests-2026-12-08.md)
- [Master project roadmap](PROJECT-STATUS.md)

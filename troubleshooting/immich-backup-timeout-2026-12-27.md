# December 27, 2026 — Immich Timeout During Scheduled Weekly Backup

**Classification:** Expected, backup-associated maintenance downtime.  
**Evidence:** December 29 Homelab Build handoff summarizing December 27 systemd, Docker, Immich and firewall log inspection.  
**Outcome:** Backup succeeded and Immich recovered without a reported configuration change.

## Observed chronology (Pacific Standard Time)

| Time | Observed event |
| --- | --- |
| **03:00** | Sunday weekly backup begins |
| **03:29:59** | Uptime Kuma reports Immich timeout |
| **03:30:59** | Monitoring records recovery |
| **03:31:24** | Immich server container startup recorded |
| **03:31:30** | Immich API initialization reported success |
| **03:31:57** | Weekly backup completes |

The monitoring alert lasted **approximately 60 seconds**. The handoff separately reports a backup duration of **31 minutes 54 seconds**. **Do not interpret the alert duration as exact application downtime**: the reported monitoring recovery timestamp actually precedes the recorded container startup timestamp. That ordering remains unresolved and should be reconciled before claiming precise availability.

## Evidence and cause

The operator reviewed:

- systemd weekly backup service logs;
- Immich container logs and Docker container state;
- UFW kernel logs and Docker bridge membership;
- the weekly backup script and its process-exit safeguards.

The weekly backup script **intentionally stops Immich** before its final consistency synchronization and starts Immich afterward. A shell **EXIT trap** is designed to restart Immich when the backup process exits. This explains a planned interval of Immich unavailability during the backup procedure.

During that period, UFW logs recorded **blocked connections originating from Uptime Kuma**. These firewall events occurred in the maintenance context. They are not by themselves evidence of hostile traffic or justification for widening firewall permissions.

## Recovery and verification

- Weekly backup completed successfully.
- Immich restarted automatically and API initialization was recorded.
- All **10 Uptime Kuma monitors** returned online.
- Inspected integrity-check batches did not report missing files.
- No out-of-memory kill was indicated by reviewed evidence.
- The backup script's configured **90-day deleted-file retention** was confirmed.
- No firewall or backup-script changes were required.

**Limitations:** The original root cause of the precise alert/recovery timestamp mismatch is not established. A successful integrity-check sample is not evidence that every file was independently restored. A one-minute availability alarm does not necessarily mean a failure; equally, automated maintenance handling must not conceal genuine failed backups.

## Potential improvement — unimplemented

Evaluate **backup-aware Uptime Kuma maintenance scheduling** around the deliberate stop/start window, but preserve failure detection and visibility when the backup overruns or Immich fails to restart. Do not claim this feature is configured or tested.

The investigation documents Linux service lifecycle analysis, Docker health and networking, firewall-log interpretation, script inspection and alert interpretation without inventing packet captures or command transcripts.

[Current Immich backup design](../automation/immich-backup.md) · [December 29 maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-29.md) · [Technical case studies](../docs/TECHNICAL-CASE-STUDIES.md).

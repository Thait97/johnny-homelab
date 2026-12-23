# December 19, 2026 — Immich v4 Controlled Application Migration

**Status:** Migration deployed and initial application/functionality checks passed on December 19, 2026. Subsequent scheduled automation compatibility and selected post-migration cleanup remain **open**.  
**Scope:** In-place Immich application upgrade with preserved PostgreSQL and Valkey major versions. No host reboot or Docker pruning.

## Subsequent maintenance checkpoint — December 21, 2026

Following this **December 19** v4.0.0 migration, a separately documented maintenance session updated Immich to **v4.0.1** and Pi-hole components. This report remains the historical v4.0.0 migration evidence; it is **not** an assertion that v4.0.0 is the latest deployed version.

[December 21 verification and remaining SMART/storage concerns](ubuntu-docker-maintenance-2026-12-21.md).

## Change objective and background

Upgrade Immich Server and Machine Learning from **v3.4.2 to v4.0.0** while protecting existing originals, database state, configuration and rollback options. This change is distinct from a PostgreSQL major-version upgrade.

The deployment was treated as a controlled maintenance change: validate backups and compatibility, stage replacement images, limit downtime, restore service, then observe logs, application behavior and scheduled follow-up jobs.

## Software version inventory

| Component | Before | After |
| --- | --- | --- |
| Immich Server | v3.4.2 | **v4.0.0** |
| Immich Machine Learning | v3.4.2 | **v4.0.0** |
| PostgreSQL | 14.19 | **14.19 (unchanged)** |
| Valkey | 9 | **9 (unchanged)** |
| Netdata user package | 2.13.0 | **2.13.1** |
| NVIDIA driver | 620.73.04 | **620.73.04 (unchanged)** |

**Do not imply** that PostgreSQL 14 → 19 was part of this change. That is a separately deferred maintenance decision.

## Pre-upgrade safety and rollback design

The Build handoff reports that the migration documentation was reviewed and existing database and photo backups verified. Before changing the Immich application images, the operator:

- Created a fresh **logical PostgreSQL backup**.
- Created and verified a **cold PostgreSQL data-directory copy**.
- Preserved recent photo differences.
- Encrypted pre-upgrade configuration.
- Preserved previous Docker images for possible rollback.
- Created a **1.1 GiB primary SSD recovery point** and **455 MiB secondary HDD recovery point**.
- Staged the application images ahead of planned downtime.
- Kept PostgreSQL and Valkey image pins unchanged.

These are distinct defensive layers; the size of a recovery point does not prove it is a complete full-library backup. The handoff did not include raw backup commands or test transcripts, so this report documents the validated steps without fabricating them.

## Controlled production transition

The migration replaced the Immich Server and Machine Learning application versions while retaining PostgreSQL and Valkey. Planned downtime was visible through Uptime Kuma and followed by an **HTTP 200 recovery observation**.

### Immediate post-deployment checks

| Verification | Recorded result |
| --- | --- |
| Immich API version | **v4.0.0 confirmed** |
| API ping | **PASS** |
| Immich containers | **4 healthy** |
| Production Docker containers | **9 running** |
| User-facing application functionality | **Confirmed by operator** |
| Planned downtime and HTTP recovery | **Observed** |
| Docker update checker | **0 pending / 0 unknown** |
| Failed systemd services | **0** |
| Ubuntu host reboot | **None** |
| Docker image pruning | **None** |

These checks support a successful **initial application migration**, not comprehensive verification of every data-processing feature or scheduled workflow.

## Outstanding post-v4 maintenance and validation

The December 19 handoff explicitly keeps the following tasks open:

| Item | Required next evidence |
| --- | --- |
| PostgreSQL major-version migration (14 → 19) | Separate approved plan, backups and rollback/testing |
| Recommended Immich server cache mount | Evaluate separately; no claim of implementation |
| Machine learning model validation | Genuine model operation after v4 |
| Custom API automation compatibility | Verify custom integrations against v4 |
| Recovery point cleanup | Only after stability and rollback criteria |
| NetworkManager restart | Deferred; not included in this upgrade |
| Aging USB backup HDD replacement | Continue monitoring; hardware purchasing remains on hold |

### Upcoming post-migration scheduled checks

**These were future verification times at the December 19, 7:21 PM PST reporting checkpoint—not verified executions.**

| Date (Pacific) | Scheduled time | Job |
| --- | --- | --- |
| Dec 19 | 8:00 PM | Encrypted configuration backup (#62) |
| Dec 20 | 2:30 AM | TikTok Review |
| Dec 20 | 2:40 AM | Screenshot Review |
| Dec 20 | 2:50 AM | Burst Review V2 |
| Dec 20 | 3:00 AM | Weekly Immich backup |
| Dec 20 | 3:30 AM | Database replication |
| Dec 20 | 7:00 PM | Daily health report |
| Dec 21 | 5:00 AM | Daily photo backup |
| Dec 23 | 4:00 AM | Patch preparation |

Do not assume a timer's presence means its post-upgrade job passed. The status of each requires genuine subsequent run evidence.

## Technical and portfolio significance

This change demonstrates **Linux application administration, compatibility review, staged containers, data and configuration protection, controlled downtime, rollback preparation and post-change testing**. It intentionally separates observed success from still-open long-tail compatibility and recovery checks.

No credentials, private network identifiers, database files, backup archives or unsanitized deployment configurations are included.

## Related documentation

[Current architecture](../architecture/current-homelab.md) · [Master project register](../docs/PROJECT-STATUS.md) · [Backup architecture](../docs/backup-architecture-2026-12-13.md) · [Encrypted configuration backups](../automation/encrypted-configuration-backups.md) · [Technical case studies](../docs/TECHNICAL-CASE-STUDIES.md).

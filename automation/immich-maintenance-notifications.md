# Immich Maintenance Job Notification Architecture — December 2, 2026

**Project:** #15 — Backup and Patch Failure Notifications
**Status:** **Implemented and controlled-tested; Pending Verification of actual scheduled-job heartbeats.**

## Goal and architecture

Provide actionable, independently handled success/failure events for three existing maintenance jobs using **Uptime Kuma Push monitors**. Notification delivery and handler errors must not make a healthy backup/patch job fail or override the actual maintenance result.

```text
Scheduled systemd job
  |-- immich-weekly-backup.service
  |-- immich-db-replicate.service
  '-- immich-patch-updater.service
         |
       systemd OnSuccess / OnFailure
         |
       reusable Python notification handler
         |
       Uptime Kuma Push monitor heartbeat
         |
       monitor state (UP / DOWN) -> configured notification
```

### Dedicated monitors

1. **Immich Weekly Backup**
2. **Immich Database Replication**
3. **Immich Patch Preparation**

Push URLs are stored in **root-only local configuration**, not in this repository. Original service/configuration files were backed up before edits. Existing service scheduling, backup/drive checks, retry behavior, retention policy and production workloads were preserved.

## Signal semantics and safety boundaries

- Successful completion triggers a **success/UP heartbeat**.
- Failed execution triggers a **failure/DOWN heartbeat**.
- Recovery sends an UP transition when the subsequent qualifying check succeeds.
- A repeated DOWN heartbeat was accepted by the monitor during testing; monitor/event semantics must be interpreted from actual notification history.
- Handler errors (e.g., unreachable notification endpoint) are recorded but **do not affect production maintenance service operation**.

Unlike an off-host watchdog, this notification system is **host-dependent**. If the Ubuntu server fails entirely, it might not be able to send a failure report. No independent alerting fallback was deployed.

## Controlled test evidence — December 2

| Test | Outcome |
| --- | --- |
| Simulated successful completion heartbeat | PASS |
| Controlled failed-job heartbeat | PASS |
| DOWN notification delivery | PASS |
| UP recovery notification delivery | PASS |
| Repeated DOWN heartbeat | Accepted |
| Notification endpoint failure handling | PASS — production job unaffected |
| Production service availability | Unaffected |

An intentionally unreachable test endpoint produced an error without impacting production job execution. **A manual heartbeat was accidentally sent to the Weekly Backup monitor during setup. It is not proof that the Sunday backup delivered a genuine scheduled heartbeat.**

## Scheduled verification checklist

- [ ] **December 3, 03:30 PST:** See genuine scheduled DB-replication success/failure heartbeat, correlate with `immich-db-replicate.service` result and logs.
- [ ] **December 6, 03:00 PST:** See genuine scheduled Weekly Backup heartbeat and successful job result; separately verify persistent completion timestamp.
- [ ] **December 9, 04:00 PST:** See genuine scheduled Patch Preparation heartbeat correlated with actual updater result; the existing Dec 2 failure must remain documented.
- [ ] Confirm temporary notification-test monitors/files were removed without deleting the three production Push monitors.
- [ ] Verify no false success signal was emitted after a failed maintenance job.

**Completion gate:** All three real scheduled integrations are observed with correct correlation, handler failures remain isolated, and temporary test resources are cleaned up.

## Limitations and next improvements

- Uptime Kuma and the monitored maintenance jobs are hosted on the **same machine**.
- Total host failure may prevent alerts; no external independent watcher yet.
- Controlled UP/DOWN tests establish notification behavior, **not** genuine scheduled heartbeats.
- Do not commit actual Push URLs, tokens, endpoints, secret-bearing configuration or raw logs that disclose them.

**Skills:** systemd success/failure hooks, Python automation, monitoring Push endpoints, reliability/error isolation, notification testing and operational evidence.

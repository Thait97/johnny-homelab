# December 1, 2026 — Docker Application Updates & Production Validation

**Status:** Controlled application maintenance completed; later same-day LVM expansion resolved the root capacity shortage without Docker deletion. **Uptime Kuma/Portainer UI, individual monitor and notification delivery verification still open.**

## Preflight and safeguards

- Reviewed Ubuntu security packages, simulated APT changes, then installed only `jq` and `libjq1`; **no packages removed**, no immediate reboot required and no APT-driven container restarts indicated.
- Confirmed Immich storage mounts, scheduled backup history and absence of active maintenance jobs.
- Created a fresh **117 MB compressed PostgreSQL recovery backup**.
- Preserved Compose settings and environment files **locally**, without publishing them.
- Used the existing shared maintenance lock to avoid overlapping backup/upgrade jobs.
- Protected PostgreSQL and Valkey from application-driven updates.

## Applied package and application changes

| Component | From | To |
| --- | --- | --- |
| `jq` | 1.8.1-4ubuntu2 | **1.8.1-4ubuntu2.1** |
| `libjq1` | 1.8.1-4ubuntu2 | **1.8.1-4ubuntu2.1** |
| Immich | **v3.4.1** | **v3.4.2** |
| Uptime Kuma | **2.5.5** | **2.5.13** |
| Portainer CE | **2.45.1** | **2.45.4** |
| OpenGym API/Web | Prior version not recorded | **1.4.5** |
| Pi-hole Docker image | Prior version not recorded | **2026.11.0** |

Pi-hole components following deployment: **Core v6.6**, **Web v6.6.1**, **FTL v6.9**.

Application groups updated: Immich, Uptime Kuma, Portainer, OpenGym and Pi-hole. PostgreSQL and Valkey were **not** upgraded.

### Immich deployment

Already-staged v3.4.2 images were deployed without a new image pull. Only Immich server and machine-learning services were recreated; PostgreSQL/Valkey stayed in place. Verified:
- Four Immich containers reported healthy.
- Local API returned **v3.4.2**.
- Server and microservices startup and WebSocket connection succeeded.
- Reviewed startup logs showed no significant errors.

### Pi-hole and OpenGym

- Saved application data, including OpenGym auth directory, and retained old images for rollback.
- Reused existing Compose configurations.
- OpenGym API and Web: both healthy.
- Pi-hole: healthy; DNS resolution test passed.

### Uptime Kuma and Portainer

These run as standalone Docker containers, not in Compose. During their update, preserved volumes, published ports, `always` restart policies, bridge and shared monitoring networks, and Portainer's Docker socket mount. Previous containers were retained with rollback names and automatic restart disabled.

Portainer initially encountered a startup connection error; after startup it **responded through its API**. Uptime Kuma passed its Docker health check. **Individual Uptime Kuma monitors, notification delivery, and both application UIs still need an explicit functional check.**

## Backup and recovery evidence

**Nov 29 weekly full library backup:** scheduled ~03:00, completed successfully at **03:30:12**; 30-day deleted-file retention unchanged.

**Dec 1 scheduled daily PostgreSQL backup replication:** began at **03:30:04**, succeeded at **03:31:33**, new Dec 1 archive replicated and verified, existing backup copies checked. This closes the previously unverified scheduled-run milestone, not a disaster-recovery test.

Additional local backup/rollback preparations: compressed **117 MB** PostgreSQL archive, configuration/data backups of Pi-hole, Uptime Kuma, Portainer, OpenGym (including authentication data), and retained previous images. Compressed archive integrity tests passed. No full restore or application-level rollback test is claimed.

## Final read-only verification — ~9:25 PM PST

```text
ok=14 changed=0 unreachable=0 failed=0
skipped=0 rescued=0 ignored=0

APT updates: 0
Docker application updates: 0
Unknown image checks: 0
Running containers: 9
Containers with healthy status: 8
Portainer: running; API verified
Tailscale: OK
Failed systemd units: 0
Weekly backup timer: active
Next weekly backup: Dec 6, 2026 at 03:00 PST
```

Five monitored application groups reported **OK**; PostgreSQL and Valkey were **PROTECTED**. Memory use: **2.6 / 7.2 GiB**; photo storage **35%** used; backup storage **12%** used.

## Root storage regression — open issue

| Metric | Nov 29 after cleanup | Dec 1 after updates |
| --- | ---: | ---: |
| Root filesystem used | **77%** | **84% — ALERT** |
| Root free | **12 GB** | **8.4 GB** |

The increase reflects retained new and rollback Docker images. **Do not mark root disk remediation complete.** Do not broadly prune images or volumes: previous versions are still valuable until application functionality has been verified.

## Later same-day storage/recovery milestones (10:19–10:40 PM PST)

The **84% / 8.4 GB** value above is a historical **pre-expansion** measurement, not the final state. A separately approved `lvextend -r -L +40G` increased the existing root LV from **54.37 to 94.37 GiB** with ext4 online growth and no reboot or container restart. Root utilization improved **84% → 48%** immediately after expansion; all recent rollback images/containers were preserved. See the [LVM case study](lvm-root-expansion-2026-12-01.md).

The later [isolated Immich representative recovery exercise](../troubleshooting/immich-disaster-recovery-2026-12-01.md) restored the **118 MiB native PostgreSQL backup**, tested 85 public tables/8 extensions and **10 original images with 10/10 authenticated API SHA-256 matches**. Three recovery containers were subsequently stopped. Full-library recovery was **not** tested.

The final **10:40 PM** Ansible verification read root **49%** used, with nine production containers running, all eight configured health checks passing, no failed systemd units, and no APT/Docker/UNKNOWN updates. Both **48%** immediately after extension and **49%** after the recovery test are retained as separate chronological observations.

## December 2, 2026 — Post-Upgrade UI and Notification Follow-Up

The December 1 monitoring UI uncertainty was resolved on December 2:

- Uptime Kuma **v2.5.13**: all five original monitors working; a manual iPhone notification received; automatic DOWN/UP notifications displayed on the Mac (apparently by iPhone mirroring, not direct iPhone receipt established).
- Portainer CE **v2.45.4**: full UI, Docker environment, container controls, logs and stats verified.
- Two stopped app rollback containers and three stopped recovery containers preserved.
- No planned production outage incurred.

This closes the existing **Project #58 post-upgrade functionality acceptance scope**, not the separate **Project #15 actual scheduled maintenance-heartbeat checks**.

The [December 2 Ansible snapshot](../services/monitoring-stack.md#december-2-2026--post-upgrade-functional-verification) also recorded **one OpenGym Docker update AVAILABLE** and **one failed systemd service**, the historical December 2 patch updater. Do not reuse December 1's earlier zero-update/zero-failed-service values as December 2 status.

## Follow-ups / acceptance gates

1. Verify Uptime Kuma UI, individual monitors and notification delivery; verify Portainer UI and Docker functionality.
2. Continue ordinary root capacity monitoring; no urgent image pruning is required after the approved 40 GiB LVM expansion. Preserve rollback resources until user-facing checks pass.
3. Controlled registry failure-path test of new Ansible update checker.
4. Examine the Wednesday patch-preparation timer journal; staged images do not prove it ran.
5. Plan isolated full Immich DB+media restoration.
6. Expand Ansible travel-readiness checks separately.

**Portfolio skills:** Linux/Ansible/Python/Bash, Docker Compose and standalone-container lifecycle, OCI metadata and digest verification, backup integrity, change control, rollback protection, DNS checks and post-deployment validation.

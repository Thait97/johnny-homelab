# December 29, 2026 — Ubuntu, NVIDIA and OpenGym Maintenance

**Evidence:** December 29 Homelab Build → GitHub Portfolio handoff. **Window:** approximately 7:42–8:05 PM PST.  
**Status:** Scoped maintenance and immediate post-change verification passed; some application-level checks and independent notifications remain outstanding. This is a dated report, **not live system monitoring**.

## Change control and APT

The operator simulated upgrades, checked boot-partition capacity, and completed a controlled package and kernel maintenance window.

| Package-management result | Verified |
| --- | ---: |
| Initially pending updates | 27 |
| First batch upgraded | 9 |
| Additional packages upgraded | 18 |
| New packages installed | 10 |
| Packages removed | 0 |
| Updates remaining at the final check | 0 |
| Package integrity | PASS |

A controlled reboot loaded Ubuntu kernel **7.0.0-56-generic**, replacing active kernel **7.0.0-48-generic**. Earlier kernels **7.0.0-44** and **7.0.0-48** were retained. **No autoremove** was performed.

### NVIDIA compatibility

The GTX 1650 NVIDIA driver changed from **620.73.04** to **620.85.02**. A transient NVML driver/library version mismatch appeared between package installation and reboot. Before rebooting, the matching new-kernel NVIDIA module and boot files were checked. Following the controlled reboot, NVIDIA telemetry recovered, reported GPU temperature was approximately **27°C**, scheduled GPU monitoring resumed and **no new GPU kernel errors were reported**.

This short-term verification does not establish indefinite stability or prove the physical GPU hardware has no defect. The earlier December 17 Nouveau incident remains documented separately.

## OpenGym container update and registry incident

Updated OpenGym web and API Docker images after troubleshooting intermittent **GitHub Container Registry IPv6 connection resets**, particularly for the API image. A successful HTTP endpoint check alone had not established reliable full-image transfer.

A temporary **hostname-specific IPv4 resolution override** was used for the affected registry download endpoint. The original hosts file was backed up, an IPv4 destination was obtained via DNS, shell EXIT traps arranged restoration, and the original hosts file was verified restored afterward.

**No persistent DNS override, global IPv6 disablement or firewall change was made.** This is a record of the verified maintenance approach, not a reusable universal fix or recommendation to pin arbitrary CDN IPs.

Deployment safety measures:

- Preserved the old web and API images with rollback tags.
- Identified persistent application storage and coach authentication directories before changes.
- Stopped OpenGym for a consistent backup.
- Created and validated a compressed recovery archive and SHA-256 checksum manifest.
- Deployed **both updated images together** and waited for container health checks.
- Verified API and web containers healthy; OpenGym HTTP returned **200**.

**Manual validation of existing OpenGym user data remains pending.** Container health and HTTP 200 do not independently prove full application-data correctness. No live registry addresses, image digest tokens, private user files or secrets appear here.

[Detailed GHCR incident record](../troubleshooting/ghcr-ipv6-download-failure-2026-12-29.md).

## Storage and SMART checkpoints

| Storage | Used | Available |
| --- | ---: | ---: |
| Root SSD | **71%** | **27 GiB** |
| Photo HDD | **35%** | **573 GiB** |
| Backup HDD | **13%** | **762 GiB** |

Root usage rose from **68% to 71%**, partly in the context of deliberate retention of kernels and rollback images. Continue capacity monitoring; do not equate deliberate retention with an immediately needed destructive prune.

| Backup HDD SMART | Dec 21 | Dec 29 |
| --- | ---: | ---: |
| Reallocated sectors | 20 | **20** |
| Pending sectors | 0 | **0** |
| Offline uncorrectable | 0 | **0** |
| CRC errors | 0 | **0** |

The known **SMART CAUTION remains** even though these observed attributes were stable. Replacement planning and an additional reliable backup copy remain priorities; purchases still require approval.

## Final production verification (dated)

| Check | Result |
| --- | --- |
| Docker containers | **9/9 running** |
| Uptime Kuma | **10/10 UP** |
| Pending APT updates | **0** |
| Pending Docker updates | **0** |
| Failed systemd services | **0** |
| Immich API | **PASS** |
| NVIDIA GPU function | **PASS** |
| Storage mounts | **PASS** |
| Weekly backup | **PASS** |
| Configuration backup | **PASS**, completed 8:05:19 PM PST |
| Daily health-report service | **PASS**, completed 8:05:37 PM PST |

The last two services exited with **status 0**. **Fresh ntfy phone delivery was not independently reverified at this checkpoint**, and must not be inferred from the exit codes.

## Open observations

- Manually verify preexisting OpenGym user data and coach authentication after the image update.
- Observe subsequent NVIDIA monitoring after the new driver/kernel.
- Monitor root space and existing backup HDD SMART caution.
- Recheck external remote access as a separately validated task.
- Confirm ntfy delivery independently if required for the notification acceptance scope.
- Retain existing rollback artifacts and previous kernels until safe removal is explicitly planned.

**No new software project completion credit, project IDs or hardware purchasing authorization are assigned by this maintenance report.**

[Weekly Immich downtime investigation](../troubleshooting/immich-backup-timeout-2026-12-27.md) · [Nouveau incident and NVIDIA migration](../troubleshooting/nouveau-gpu-timeout-2026-12-17.md) · [Current architecture](../architecture/current-homelab.md) · [Portfolio home](../README.md).

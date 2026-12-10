# December 7, 2026 — Post-Travel Ubuntu and OpenGym Maintenance

**Status:** Verified completion of eligible Ubuntu package upgrades, controlled reboot, and OpenGym Docker application update.
**Evidence date:** December 7, 2026, final snapshot approximately 9:37 PM PST.
**Scope:** Existing Ubuntu production homelab; no purchases, broad Docker pruning, new service deployment, or forced Ubuntu phased updates.

## Ubuntu package and kernel maintenance

The session initially found **30** available package updates. **26 eligible** packages were installed; **four GStreamer packages were deferred by Ubuntu phasing** and were *not* forcibly installed. No packages were removed.

The kernel was upgraded from **7.0.0-44-generic** to **7.0.0-48-generic** through a controlled reboot. The new running kernel was confirmed, and the older kernel was retained as a rollback option.

Post-reboot verification established:

- Required photo and independent backup storage mounted correctly.
- Nine production Docker containers running.
- Existing maintenance timers preserved.
- Zero failed systemd services after reboot.
- No additional reboot required.

The earlier **December 2 patch updater failure remains an historical incident**, even though its failed systemd unit state was cleared by the later reboot. Do not describe that cleared state as proof of a successful repaired scheduled updater run.

## OpenGym controlled update

Before updating OpenGym:

- Docker Compose configuration validated.
- Persistent OpenGym application, authentication and configuration data backed up **locally**.
- December 1 rollback images retained.
- Additional December 7 rollback image tags created.

API and Web images were updated. Both OpenGym containers passed health checks, and application functionality was confirmed by the operator. Nine production containers remained running afterward; no other applications were redeployed and no broad Docker prune was used.

**The exact new OpenGym version was not present in the handoff; it is intentionally not claimed here.** The resulting Docker update checker reported **zero available application updates** and **zero UNKNOWN checks**.

No authentication data, environment files, backup archives or sensitive paths are published here.

## Related backup and monitoring work

- The [December 6 full backup](../automation/immich-backup.md) succeeded, recorded its persistent completion timestamp and confirmed the intended 30-day retention cleanup.
- [Daily PostgreSQL replication](../automation/immich-database-replication.md) was verified December 7 with a genuine notification.
- [Ansible V2](../automation/ansible-health-check-v2.md) passed 19 read-only tasks and reported overall **ATTENTION**, not READY.
- [Patch updater](../automation/immich-patch-preparation.md) and its genuine scheduled notification still await **December 9** verification.

## Final recorded operational snapshot

| Check | December 7 recorded result |
| --- | --- |
| Kernel | **7.0.0-48-generic** |
| Root filesystem | **52% used** |
| Photo drive | **35% used** |
| Backup drive | **12% used** |
| Memory use | **2.4 / 7.2 GiB** |
| Production Docker containers | **9 running** |
| Failed systemd services | **0** |
| Docker application updates | **0** |
| Unknown Docker checks | **0** |
| Ubuntu updates | **4 deferred/phased** |
| Immich | **v3.4.2** |
| Pi-hole / Portainer / Uptime Kuma / OpenGym | **OK** |
| Tailscale backend | **Running** |
| Reboot required | **No** |
| Uptime Kuma monitor states | **7 UP, 0 DOWN, 1 UNKNOWN** |
| Overall travel readiness | **ATTENTION** |

Post-travel maintenance was successful, but **the single UNKNOWN monitor, off-LAN test limitation and pending December 9 scheduled checks mean the host is not documented as READY**.

## What was learned

Phased apt updates should not be forced merely to force a zero-updates counter; controlled kernel reboots require service and mount checks; application rollback preparation is separate from image update success; and green Ansible task status must not be confused with an all-clear readiness assessment.

## December 9 Evening — Later Ubuntu Security Maintenance and Controlled Reboot

A subsequent approved Ubuntu security update and controlled reboot were completed. Post-reboot checks verified photo and independent backup mounts, backup prerequisites, timer schedules and **IPv4/IPv6 firewall persistence**. The host reported **zero outstanding APT updates**, **no additional reboot required**, **zero failed systemd units** and **nine running production containers**.

This is distinct from the **December 7** entry above, which correctly recorded four phased updates at that earlier observation. The evening **December 9** results supersede those values *for that specific snapshot*, not for the historical Dec 7 event. [Companion Docker/Portainer security case study](../security/docker-security-hardening-2026-12-09.md).


# November 29, 2026 — Ubuntu Maintenance, Docker Cleanup and Kernel Upgrade

**Status:** Maintenance performed and verified on the original Ubuntu homelab server.

## Problem and investigation

The root filesystem was **81% used**, with approximately **9 GB free**. Read-only inspection narrowed usage to **~30 GB under `/var`**, **~27 GB under `/var/lib`**, and **~25 GB under `/var/lib/containerd`**. Docker reported **25.84 GB** of images.

The goal was to reclaim space without damaging Immich, the existing backups or images intentionally staged for a later upgrade.

## Targeted, reversible-scope Docker cleanup

Removed five **stopped** containers:

- `nextcloud-app`
- `nextcloud-cron`
- `nextcloud-db`
- `nextcloud-redis`
- `bold_napier`

Removed four no-longer-needed images:

- `nextcloud:apache`
- `mariadb:lts`
- `redis:alpine`
- `hello-world:latest`

**No Docker volumes were deleted.** Preserved the current Immich images and deliberately staged Immich **v3.4.2** images. Broad Docker pruning was avoided because unused images may be intentionally staged.

| Metric | Before | After |
| --- | ---: | ---: |
| Root filesystem used | 81% | 77% |
| Root filesystem available | ~9 GB | 12 GB |
| Image count | 24 | 20 |
| Docker image storage | 25.84 GB | 23.81 GB |

**Lesson:** Reclaimable storage should be examined at the image/container/volume layer; uncontrolled pruning can erase useful rollback or pre-staged resources.

## Package upgrades

Simulated the proposed APT upgrade set, which reported:

```text
16 upgraded, 0 newly installed, 0 to remove, 0 not upgraded.
```

Then installed reviewed upgrades including:

| Component | Verified resulting version |
| --- | --- |
| Docker Engine | **29.10.1** |
| Docker Buildx | **0.39.1** |
| Docker Compose | **5.8.1** |
| Ubuntu | Remaining available packages, including firmware utilities and libraries |

Docker Engine restart during the package work caused container restarts; **all nine production containers recovered** afterward. The full exact package list was not provided in this handoff and is not invented here.

## Kernel upgrade and controlled reboot

A reboot was required after updates to `linux-image-7.0.0-44-generic` and `linux-base`. Before reboot, checked backups, expected service recovery, enabled services and timers, free storage, and that no maintenance job was running.

Executed **one controlled reboot** and verified running kernel:

```text
7.0.0-44-generic
```

Post-reboot findings:

- Docker, containerd, Tailscale and SSH socket **active**.
- All **nine** Docker containers running.
- **Eight** containers healthy; **Portainer running without a defined health check**.
- All **five** automation timers enabled and active.
- No further reboot required.

Portainer being **running** is intentionally not described as passing a Docker health check.

## Ansible validation from Mac

Used existing read-only playbook:

```bash
ansible-playbook -i ~/ansible-homelab/inventory.ini ~/ansible-homelab/homelab-health-check.yml
```

Recorded recap:

```text
server1: ok=12 changed=0 unreachable=0 failed=0
```

Observed status dashboard:

| Check | Result |
| --- | --- |
| Uptime | 3 hours, 31 minutes |
| Memory | 2.3 GiB / 7.2 GiB |
| Root disk | 77% used |
| Photo disk | 35% used |
| Backup disk | 12% used |
| Docker | 9 containers running |
| Tailscale | OK |
| Weekly backup timer | Active |
| Failed systemd units | 0 |
| Available updates | 0 |

Independent post-reboot checks established the full five-timer status and lack of reboot requirement. The above recap does **not** prove every future backup or application-level operation succeeded.

## Result and next work

Successfully reclaimed space, preserved production and staged images, upgraded Docker/Ubuntu/kernel, and demonstrated post-reboot recovery. **Travel-readiness automation enhancements are proposed, not implemented**: see [Travel Check Checklist](../docs/travel-check-checklist.md) and the [Ansible enhancement roadmap](../automation/ansible-health-check.md).

No data-volume removal, Immich migration, full disaster-recovery restore test, or new service deployment is claimed.

**Skills demonstrated:** Linux disk-usage investigation, targeted Docker cleanup, safe package simulation, kernel upgrades, reboot preparation, systemd, network/service verification, Ansible.

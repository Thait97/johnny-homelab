# Linux GPU timeout incident and controlled NVIDIA driver migration

**Incident date:** December 17, 2026 (PST)  
**Status:** Remediation deployed; approximately 48 hours without recurrent matching errors observed by December 19, with ongoing monitoring. Original root cause and physical GPU condition unconfirmed.  
**Scope:** Existing Ubuntu production homelab; no hardware replacement.

## Summary

Unusually loud PC fans were noticed in the morning. The host was later found powered off and subsequently restarted. Investigation of the previous boot identified repeated Nouveau GPU timeouts and a graceful power-button-initiated shutdown. A household member confirmed manually shutting the system down. The GPU error stream started well before the shutdown; the exact cause of the fan noise and the underlying reason for the GPU timeouts remain unproven.

## Evidence and chronology

| Time (PST) | Observed event |
| --- | --- |
| 02:36 | Earliest matching GPU error in the retained previous-boot logs |
| 02:50 | Burst Review V2 completed; 265 candidates, 175 protected, 16 verified additions, zero API failures |
| 11:38:00 | Nouveau GPU timeout and kernel warning involving Xorg and GPU memory management |
| 11:38:43 | First short power-button event; systemd-logind initiated shutdown |
| 11:38:59–11:39:14 | Three additional short power-button events |
| 11:40:15 | Orderly power-off; filesystems synchronized |
| 14:03:34 | Host booted again |
| 15:03 | NVIDIA package installation verified; nine containers still running |
| 15:07–15:08 | Planned reboot: real Immich DOWN and UP notifications observed |
| 15:10 | GPU telemetry and scheduled timers verified |
| 15:15 | Ansible V3 completed 19 tasks, zero changes, zero failed or unreachable |

The previous-boot journal contained **158,647 lines matching the Nouveau timeout/stalled/fault/error filter**. This is a count of matching log entries, not independent failures. Representative sanitized signature:

```text
nouveau: timer: stalled
nouveau: timeout
drivers/gpu/drm/nouveau/nvkm/subdev/mmu/vmmtu102.c:45
tu102_vmm_flush [nouveau]
Comm: Xorg
```

Burst Review ran successfully after the earliest logged GPU error, so the scheduled run did not initiate that first recorded error. GPU temperature and fan telemetry were unavailable before migration; no evidence establishes an overheating event or physically defective GPU.

## Diagnosis and controlled change

- GPU: MSI NVIDIA GeForce GTX 1650 (TU117), 4 GiB VRAM. CPU: Intel Core i5-9100F.
- Ubuntu running kernel `7.0.0-48-generic`; previous `7.0.0-44-generic` retained.
- `ubuntu-drivers devices` recommended `nvidia-driver-620-open`. Secure Boot was disabled; matching kernel headers and an Ubuntu precompiled kernel module were available.
- Immich server and machine-learning containers had no explicit GPU device requests or direct device mappings. Their workloads were not changed.
- Package simulations compared a driver-only plan and a combined plan including DKMS (59 new packages for the latter). The final plan selected 27 new packages, no upgrades/removals and no DKMS, using the generic precompiled module metapackage.
- Before installation, a root-restricted 67 MB rollback backup preserved graphics/module/GRUB/initramfs configuration, the installed and manual package inventories, the current initramfs and the simulated install plan. Six SHA-256 checks passed. This is not a full-system image.
- The user approved the targeted migration and a controlled reboot. Exact plan rechecked before installation; all 27 newly installed packages recorded for potential targeted rollback.

Approved package selection (historical record, not a universal installation command):

```bash
apt-get -s install linux-modules-nvidia-620-open-generic \
  nvidia-driver-620-open nvidia-dkms-620-open-
```

The real installation used the same package selection with `--no-remove`, after verifying prerequisites and the saved plan. No unrelated updates, app changes, backup policy changes, or hardware purchases were included. Restart was performed separately after package/module and mount checks.

## Immediate verification

| Check | Dated result |
| --- | --- |
| Active kernel driver | `nvidia`, replacing Nouveau |
| NVIDIA module | 620.73.04 |
| GPU temperature | 27.19 °C |
| GPU fan report | 35% |
| GPU utilization | 0% |
| GPU power | 7.50 W |
| VRAM use | 15 / 4096 MiB |
| Matching GPU errors in new boot at 15:10 | None observed |
| Docker | 9 running; eight marked healthy and Portainer running |
| Uptime Kuma | 9/9 UP |
| Photo and backup mounts | Both mounted |
| Failed systemd units | 0 |
| Seven displayed automation timers | Next runs scheduled: SMART, Screenshot Review, Burst Review, DB replication, daily copy-only, weekly backup, patch preparation |
| Ansible V3 | ok=19, changed=0, unreachable=0, failed=0; readiness ATTENTION |

During the planned reboot, Uptime Kuma sent an actual Immich DOWN alert (connection refused) to the iPhone over cellular data, and a subsequent HTTP 200 recovery alert was observed on the Mac. This validates service detection and real notification delivery; it does not establish that same-host monitoring can detect the entire host being offline.

Ansible initially failed with public-key authentication; the local SSH agent had no identities. After restoring access with the existing key, the playbook succeeded. No server authentication weakening was required. Outstanding notices include 19 available Ubuntu updates, Immich 3.4.3 available from 3.4.2, off-LAN connectivity testing, and the pre-existing backup HDD SMART caution (20 known reallocations).

## December 19 follow-up — stability observation and GPU monitoring

The December 19 Build → Roadmap handoff reports **approximately 48 hours without recurring matching GPU kernel errors** following the December 17 Nouveau-to-NVIDIA migration. This supports a **successful observation-window remediation**, but it does not prove the original fault mechanism or a permanently healthy GPU; no comprehensive stress test is claimed.

An automated **five-minute GPU monitoring** implementation now checks NVIDIA telemetry and relevant error conditions, integrates with **Uptime Kuma Push**, and has **verified controlled DOWN and recovery notifications** plus recurring monitoring execution. It is **implemented existing maintenance/monitoring scope**, not a separate completed project ID.

| NVIDIA GTX 1650 metric | December 19 reading |
| --- | --- |
| Driver | **620.73.04** |
| CUDA reported | **13.5** |
| Temperature | **27°C** |
| Power draw | **7 W** |
| Fan | **35%** |
| VRAM | **17/4096 MiB** |
| GPU utilization | **0%** |

**Limitations:** Historical fan noise, Nouveau timeout root cause, potential physical hardware defects and thermal history remain unconfirmed. The checkpoint was not a dedicated stress test or hardware certification. Further kernel error checks and safe trend monitoring should continue. No new hardware purchases, additional roadmap ID, or completion credit were authorized.

### Historical plan versus actual follow-up

The original December 18/19 items in the preceding section were written **before** the observation window. As of the December 19 handoff, the five-minute GPU monitor and controlled alerts **were implemented and verified**, and the approximately 48-hour window had no matching recurrence. The historical plan below is retained unchanged as incident chronology, not a present-tense claim that monitoring is still unimplemented.

## Follow-up and completion gates

- **December 18 (planned):** begin read-only GPU stability check and design a targeted GPU monitoring extension. Collect temperature, reported fan speed, power/utilization, driver accessibility and relevant new kernel errors. Test missing telemetry and simulated failure/recovery in isolation; use a dedicated Uptime Kuma push monitor only after implementation approval. Protect credentials, avoid generating actual hardware faults, preserve existing monitors and production workloads, and do not automatically reboot or change fan settings. This monitoring has not yet been implemented.
- **December 19 after 15:10 PST:** review telemetry and logs over the 48-hour observation period, accounting for any intervening reboot or missing logs. Reverify services, timers, backups and alerts. If errors recur, investigate driver/power/PCIe/hardware causes and review rollback options; do not assume hardware failure or permanent resolution.
- Defer unrelated production updates during the observation window where practical. Preserve prior kernels and rollback artifacts.

## December 29 follow-up — New Ubuntu kernel and NVIDIA driver

During the December 29 controlled maintenance window, the active Ubuntu kernel advanced to **7.0.0-56-generic** and NVIDIA driver to **620.85.02**. A temporary NVIDIA NVML driver/library mismatch after package installation was addressed by a **controlled reboot**, after checking matching driver module and boot files. New telemetry reported approximately **27°C**, scheduled GPU monitoring resumed, and **no new GPU kernel errors were reported** at the check.

Previous kernels were retained, and no autoremove was performed. This follow-up neither proves physical GPU health nor reinterprets the original December 17 Nouveau root cause. [December 29 maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-29.md).

## Related public reports

These contain similar symptoms/signatures; they do not establish this host's root cause.

- [Pop!_OS GitHub issue #3363 (August 2024)](https://github.com/pop-os/pop/issues/3363) — Nouveau timeout, Xorg and the same memory-management function/source file.
- [Ubuntu bug #2066931 (July 2024 mailing-list archive)](https://www.mail-archive.com/desktop-bugs@lists.ubuntu.com/msg816278.html) — repeated Nouveau GPU warnings with matching function.
- [Ubuntu bug #2091801 (December 2024 mailing-list archive)](https://www.mail-archive.com/ubuntu-bugs@lists.ubuntu.com/msg6121659.html) — similar timer stalls, a different function; links to upstream Nouveau issue #401.
- [Garuda Linux (2022)](https://forum.garudalinux.org/t/msi-ge76-raider-nvidia-card-no-go/20820) — matching timer stall and memory-management warning.
- [NVIDIA open kernel modules issue #1677](https://github.com/NVIDIA/open-gpu-kernel-modules/issues/1677) — separate 620.73.04 runtime power-management issue on a different laptop GPU/configuration; not evidence of recurrence here.

## Skills demonstrated

Linux journal analysis, incident triage, fault isolation, dependency simulation, scoped change control, backup verification, kernel module selection, production recovery, notification validation and post-change regression testing.

**Evidence boundary:** Results reflect supplied terminal screenshots and operator confirmation, not direct live inspection. No credentials, raw backups, private network addresses or personal screenshots are published.

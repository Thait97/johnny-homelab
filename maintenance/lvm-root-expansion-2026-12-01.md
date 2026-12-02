# Ubuntu Root LVM Capacity Expansion — December 1, 2026

**Project:** #21 — Root Disk Capacity Monitoring  
**Status:** **Completed** — approved online capacity expansion and post-change verification  
**Last verified:** December 1, 2026, 10:19 PM PST (rollback protection); final overall Ansible check 10:40 PM  
**Scope:** Root volume only; no Docker cleanup, image deletion, drive replacement, or reboot.

## Problem and diagnosis

After the December 1 application upgrades, root usage increased to **84%**, leaving **8.4 GiB** free. Earlier cleanup was not sufficient and retained Docker rollback images were valuable. Inspection found that the existing **111.8 GiB physical boot SSD** had approximately **54.37 GiB unallocated within LVM**, providing a safer alternative to deleting rollback resources.

| Component | Before |
| --- | ---: |
| Boot SSD (physical) | 111.8 GiB |
| LVM volume group | `ubuntu-vg`, about 108.73 GiB total |
| Root logical volume | `ubuntu-lv`, 54.37 GiB |
| Root filesystem | ext4, about 54 GiB |
| Unallocated VG capacity | 54.37 GiB |

## Engineering alternatives

- **Broad Docker prune:** Rejected because existing and rollback images were intentionally preserved; could eliminate recovery options.
- **Targeted image cleanup:** Possible later, but insufficient without examining per-image use and rollback protection.
- **Replace/clone boot drive:** Higher-risk downtime and migration, unnecessary with usable unallocated LVM space.
- **Expand existing root LV/ext4 online:** **Selected** after inspecting volumes, safety checks and a dry-run/simulation.

## Pre-change safety gates

- SSD SMART overall health **passed**; no matching recent kernel storage errors.
- Existing root confirmed **ext4** on the intended LV; drive/VG identities checked.
- Both independent photo and backup drives mounted correctly.
- Latest scheduled backup reported success.
- No active backup or patch maintenance jobs.
- LVM metadata backed up to the **independent backup drive**.
- Expansion operation simulated before modification.
- User explicitly approved the **40 GiB** root expansion.

## Approved command and outcome

```bash
sudo lvextend -r -L +40G /dev/ubuntu-vg/ubuntu-lv
```

The `-r` option grew the filesystem along with the LV. The change completed **online** without a reboot or production container restart.

| Metric | Before | Immediately after |
| --- | ---: | ---: |
| Root LV | 54.37 GiB | **94.37 GiB** |
| Root filesystem capacity | ~54 GiB | **~93 GiB** |
| Root utilization | **84%** | **48%** |
| Free root space | **8.4 GiB** | **47 GiB** |
| Unallocated VG | 54.37 GiB | 14.37 GiB |

**40 GiB additional LV allocation**, about **37.8 GiB additional free filesystem space**, and **36 percentage points lower root utilization**. **Zero GiB recovered by deleting files.** No hardware purchases; no images, containers or volumes deleted.

The **48%** figure is the immediate post-expansion measurement. The later complete recovery exercise raised usage slightly; final **10:40 PM** Ansible reading was **49%**. Both measurements are preserved with their actual contexts.

## Protected rollback resources — final verification 10:19 PM

- Two previously stopped **Portainer and Uptime Kuma rollback containers** still existed with automatic restart disabled.
- Their image IDs still available.
- All five December 1 application rollback image tags preserved.
- Immich Server and ML images for **v3.4.0**, **v3.4.1**, and **v3.4.2** remained present.
- Production workloads passed post-expansion checks.

## Limitations and follow-up

This operation increased root filesystem capacity **within the same SSD**; it is not a disk replacement, a backup, or a disaster-recovery test. A full boot SSD recovery procedure remains untested. Continue monitoring root capacity and preserve deliberate rollback policies.

**Skills:** LVM, ext4, SMART and kernel-log diagnosis, dry-run change control, metadata backup, capacity planning, systemd/Docker safety, post-change verification.

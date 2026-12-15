# Hardware & Hardware-Dependent Roadmap

**Updated:** December 13, 2026 · **Canonical source of truth:** [Master project register](PROJECT-STATUS.md)

This dashboard inventories the **24 existing unfinished hardware-dependent workstreams, IDs #26–49**, while keeping the already-completed Lenovo M720q controller setup (#25) in the original completed baseline. It does **not** authorize purchases or implementation. Status changes belong in the master register.

## Hardware-only status

| Status | Count |
| --- | ---: |
| In Progress (design/planning, not deployment) | **3** |
| Planned | **7** |
| Research | **10** |
| Blocked / On Hold | **4** |
| **Hardware-dependent unfinished total** | **24** |

**Purchasing: HOLD.** The December 13 software-first milestone required **$0 additional hardware spending**. No rack, new mini PC, AI workstation, upgraded DAS or switch purchase is authorized by this plan. Hardware project counts **never enter the 51-project software denominator**.

## Existing inventory (#26–49)

| ID | Workstream | Status |
| --- | --- | --- |
| [#26](PROJECT-STATUS.md#26-nas-storage-expansion-integration) | NAS storage expansion integration | Blocked / On Hold |
| [#27](PROJECT-STATUS.md#27-3d-printed-six-bay-nas-enclosure) | 3D-printed six-bay NAS enclosure | Research |
| [#28](PROJECT-STATUS.md#28-fusion-360-cad-six-bay-model) | Fusion 360 CAD six-bay model | Research |
| [#29](PROJECT-STATUS.md#29-custom-19-inch-2u-nas-rack-mount) | Custom 19-inch 2U NAS rack mount | Research |
| [#30](PROJECT-STATUS.md#30-hdd-coolingairflow) | HDD cooling/airflow | Research |
| [#31](PROJECT-STATUS.md#31-external-drive-psu-and-power-safety) | External drive PSU and power safety | Blocked / On Hold |
| [#32](PROJECT-STATUS.md#32-asm1166-vs-lsi-hba-selection) | ASM1166 vs LSI HBA selection | Research |
| [#33](PROJECT-STATUS.md#33-satasas-cable-and-drive-power-distribution) | SATA/SAS cable and drive power distribution | Research |
| [#34](PROJECT-STATUS.md#34-zfs-pool-design-and-disk-tests) | ZFS pool design and disk tests | Planned |
| [#35](PROJECT-STATUS.md#35-nas-smbnfs-shares) | NAS SMB/NFS shares | Planned |
| [#36](PROJECT-STATUS.md#36-nas-backup-and-recovery-design) | NAS backup and recovery design | Planned |
| [#37](PROJECT-STATUS.md#37-18u-19-inch-rack-layout) | 18U 19-inch rack layout | In Progress |
| [#38](PROJECT-STATUS.md#38-homelable-18u-rack-visualization) | Homelable 18U rack visualization | In Progress |
| [#39](PROJECT-STATUS.md#39-onshape-physical-fit-modeling) | Onshape physical-fit modeling | In Progress |
| [#40](PROJECT-STATUS.md#40-rack-patch-panel-and-switch) | Rack patch panel and switch | Research |
| [#41](PROJECT-STATUS.md#41-25gbe-nascompute-networking) | 2.5GbE NAS–compute networking | Planned |
| [#42](PROJECT-STATUS.md#42-rack-monitoring-screen) | Rack monitoring screen | Planned |
| [#43](PROJECT-STATUS.md#43-ups-and-rack-power-management) | UPS and rack power management | Research |
| [#44](PROJECT-STATUS.md#44-jellyfin-mini-pc) | Jellyfin mini PC | Research |
| [#45](PROJECT-STATUS.md#45-dedicated-infrastructure-mini-pc) | Dedicated infrastructure mini PC | Planned |
| [#46](PROJECT-STATUS.md#46-raspberry-pi-infrastructure-roles) | Raspberry Pi infrastructure roles | Research |
| [#47](PROJECT-STATUS.md#47-ai-rtx-3090-workstation) | AI RTX 3090 workstation | Blocked / On Hold |
| [#48](PROJECT-STATUS.md#48-centralized-nasmedia-architecture) | Centralized NAS/media architecture | Planned |
| [#49](PROJECT-STATUS.md#49-future-immichjellyfin-service-migration) | Future Immich/Jellyfin service migration | Blocked / On Hold |

## Hardware themes and guardrails

**Storage and NAS:** Lenovo M720q TrueNAS controller setup has been documented as completed in original #25. Actual future DAS, bay integration, power safety, ZFS and SMB/NFS production deployment are separate unfinished tasks.

**Rack and networking:** An 18U all-black design, patch panel, switch, monitoring display, UPS and 2.5GbE links remain plans or research. Work in Homelable/Onshape does not prove physical fitment or assembly.

**Compute:** Dedicated Jellyfin/infrastructure nodes, Raspberry Pi roles and RTX 3090 workstation require approved technical justification and eventual purchase permission.

**Migration:** Do not move Immich media or metadata until backup/recovery, permissions and safe rollback have been validated.

**Historical preservation:** The original **36/60 — 60%** milestone remains recorded in the [master project history](PROJECT-STATUS.md), even though the primary **software** progress is tracked separately in the [Software Roadmap](SOFTWARE-ROADMAP.md).

[Software dashboard](SOFTWARE-ROADMAP.md) · [Master project status](PROJECT-STATUS.md) · [Repository README](../README.md).

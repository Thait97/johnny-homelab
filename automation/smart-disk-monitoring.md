# SMART Disk Monitoring and Alerts — Project #61

**Project status:** Completed — December 14, 2026, **9:30:02 PM PST**  
**Track:** Phase 2 — Advanced Software & IT Operations  
**Evidence basis:** December 14 Homelab Build → Roadmap handoff. This is operator-supplied verification, **not a new live server inspection**.  
**Skills demonstrated:** Linux storage diagnostics · smartmontools · Python · systemd · Uptime Kuma · secure notification handling · preventive maintenance

## Objective

Establish repeatable, scheduled SMART health monitoring for **all three production physical drives**, including a USB-connected backup HDD, and make actionable disk-health failures visible through remote alerts. The goal is early detection and traceable maintenance decisions—not a guarantee that physical disk failure can be prevented.

This project extends existing storage checks with individual drive baselines and a scheduled monitoring path. It is **distinct from** backup integrity validation and does not replace actual file restores or independent backup copies.

## Implemented architecture

```text
          Linux server — three physical production drives
                          |
                   SMART diagnostics
           +--------------+--------------+
           |              |              |
        Boot SSD      Immich HDD     USB backup HDD
           |              |              |
           +--------------+--------------+
                          |
                Python SMART monitor
                          |
                systemd 30-minute schedule
                          |
                 Uptime Kuma Push
                          |
               Dedicated health monitor
                          |
           Controlled DOWN / UP notifications
                          |
                   Phone alert delivery
```

The user verified **three physical production drive baselines**. The existing smartmontools monitoring configuration was extended to cover the USB backup HDD while preserving the original configuration and persistent disk identifiers. A Python monitor runs automatically from systemd every **30 minutes** and reports its status to a dedicated Uptime Kuma Push monitor.

This diagram is architectural documentation, **not a copy of production source or an assertion that every component is independently hosted**. No source code, private identifier, drive serial, Push URL or secret is embedded.

## SMART diagnostic methodology

The operator inventoried the drives and established baseline SMART health data before enabling periodic assessment. This provides a repeatable reference for future changes rather than relying solely on one point-in-time health flag.

| Production drive | December 14 verified assessment | Interpretation |
| --- | --- | --- |
| Boot SSD | **PASS** | Passed the configured monitoring checks at verification time. |
| Primary Immich photo HDD | **PASS** | Passed the configured monitoring checks at verification time. |
| USB-connected backup HDD | **CAUTION** | **20 previously known reallocated sectors**; requires close monitoring and eventual replacement planning. |

**A PASS is not a lifetime-health guarantee.** A drive can fail without a warning, and SMART attribute availability differs by device, controller and transport.

### USB backup HDD considerations

USB bridges may expose SMART information differently than direct SATA connections. The verified implementation extended smartmontools coverage to the USB backup disk and preserved stable identifiers to reduce confusion if kernel device names change.

The handoff **does not specify** the USB bridge chipset, the exact smartctl transport option, the full attribute policy, a self-test schedule, or observed standby/wake behavior. Those details must not be inferred. Monitoring should continue to observe potential effects on USB disk standby, availability and detection reliability.

## Scheduling and notification safeguards

- **Automation:** Python-based drive-health evaluation scheduled every **30 minutes** through systemd.
- **Monitoring:** A dedicated Uptime Kuma Push monitor receives health state.
- **Credential protection:** Notification credentials are protected through **root-only permissions**, rather than being published in this repository.
- **Original configuration:** Existing smartmontools settings, prior monitoring configuration and persistent drive identities were preserved for rollback/diagnosis.
- **Operational separation:** This project did not require restarting Immich or Docker, changing backup schedules/retention, or purchasing hardware.

**No exact Python source or unit file was supplied with the handoff.** Therefore this case study intentionally documents validated architecture and outcomes without fabricating a script, service file, timing configuration or command output.

## Controlled alert testing

Controlled **DOWN and UP** monitor transitions were verified, including successful **phone notification delivery**. These checks establish that the configured monitoring/notification path responds to tested state changes. They **do not** demonstrate an induced disk failure or guarantee delivery during host-wide/network-wide outages.

## Genuine scheduled verification

**December 14, 2026, 9:30:02 PM PST:** The first actual scheduled execution passed and its heartbeat was verified.

| Acceptance evidence | Observed result |
| --- | --- |
| Three physical drives inventoried and baselined | **PASS** |
| Boot SSD | **PASS** |
| Immich photo HDD | **PASS** |
| USB backup HDD | **CAUTION** — 20 previously known reallocated sectors |
| 30-minute scheduled monitoring | **PASS** — genuine run at 21:30:02 PST |
| Uptime Kuma Push heartbeat | **PASS** |
| Controlled DOWN/UP alert behavior | **PASS** |
| Phone notification delivery | **PASS** |
| Systemd failed units at handoff | **0** |
| Uptime Kuma dashboard at handoff | **9/9 UP** |

The dashboard and service counts are a **dated snapshot**, not continuous live status.

## Operational risk and replacement recommendations

The **USB backup HDD is an aging risk** because it already has **20 reallocated sectors**. A passing periodic heartbeat does not negate that risk. The prudent next actions are to:

1. Track whether reallocated-sector counts rise, whether additional disk/transport errors emerge, and whether SMART reads remain consistent.
2. Continue verifying backup success and representative data recoverability independently of the SMART monitor.
3. Prepare a **replacement and migration plan** for the USB backup disk when purchasing is approved; validate any new drive and copied data before retiring the old one.
4. Consider additional independent backup coverage and avoid assuming the one backup drive is sufficient protection for irreplaceable data.

**Hardware purchasing remains on hold; $0 additional hardware spending was authorized for Project #61.** No immediate replacement purchase is claimed.

## Limitations and next observation

- SMART monitoring can warn about some degradation patterns but **cannot guarantee prevention or prediction of disk failure**.
- **No actual physical disk failure was induced**; alert testing was controlled.
- The **20 reallocated sectors were previously known**, not newly caused or discovered by monitoring.
- Longer-term alert reliability, attribute trends and USB standby behavior remain to be observed.
- Same-host alert dependencies may not provide independent whole-host outage detection; that remains a separate planned workstream.
- No complete source code, screenshots, raw SMART serials, private storage identifiers or Push credentials are available for public publication.
- The aging USB backup HDD remains a replacement priority **without purchase authorization**.

## Related work

- [Master register — Project #61](../docs/PROJECT-STATUS.md#61-smart-disk-monitoring-and-alerts)
- [Phase 2 software roadmap](../docs/SOFTWARE-ROADMAP.md)
- [Immich layered backup architecture](../docs/backup-architecture-2026-12-13.md)
- [Monitoring and alerts](../services/monitoring-stack.md)
- [Technical case studies](../docs/TECHNICAL-CASE-STUDIES.md)

**Portfolio takeaway:** The project demonstrates practical Linux disk inventory, risk-aware SMART interpretation, USB storage diagnostics, scheduled Python/systemd automation and verified alert delivery—while accurately distinguishing monitoring from physical redundancy and tested data recovery.

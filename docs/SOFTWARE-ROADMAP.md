# Software Roadmap — Phase 1 and Phase 2

**Updated:** January 1, 2027 · **Canonical source of project status:** [Master project register](PROJECT-STATUS.md)

This is a **software-only navigation dashboard**, not a second independent status register. Change project statuses, dates and completion evidence in the master register first, then reconcile this view. Hardware-dependent projects are excluded from every software progress denominator.

## Overall software completion

**38 of 53 software projects verified completed — 71.7%**

| Metric | Value |
| --- | ---: |
| Verified completed software projects | **38** |
| Phase 2 registered software projects | 17 |
| Total software projects | **53** |
| Remaining software projects | **15** |
| Primary software completion | **38/53 — 71.7%** |

🟩🟩🟩🟩🟩🟩🟩🟨🟨🟨 **71.7%**, approximated in ten segments. Green = verified complete; yellow = remaining. The numeric fraction is authoritative.

## Phase completion

| Phase | Completed | Total | Result |
| --- | ---: | ---: | --- |
| **Phase 1 — Production Infrastructure** | **36** | **36** | **100% complete** |
| **Phase 2 — Advanced Software & IT Operations** | **2** | **17** | **11.8% complete; 13 Planned, 1 In Progress, 1 Pending Verification** |

**Phase 1:** Completed defined-scope software-first workstreams from the original register, **excluding hardware-dependent IDs #26–49**. These include some hardware-controller setup and desktop-lab software tasks classified in the original software-first completion count. The classification retains the approved 36-project baseline; it does not claim that every Phase 1 task was exclusively code.

**Phase 2:** Transition from initial infrastructure deployment to more advanced professional systems operations, monitoring, security verification, CI, recovery, IAM and service desk skills. **Planned work is not implemented experience.**

### Phase 2 — registered projects

| ID | Project | Priority | Status |
| --- | --- | --- | --- |
| [#61](PROJECT-STATUS.md#61-smart-disk-monitoring-and-alerts) | SMART Disk Monitoring and Alerts | Critical | Completed |
| [#62](PROJECT-STATUS.md#62-automated-configuration-backups) | Automated Configuration Backups | Critical | Pending Verification |
| [#63](PROJECT-STATUS.md#63-non-immich-data-backup-coverage) | Non-Immich Data Backup Coverage | Critical | Planned |
| [#64](PROJECT-STATUS.md#64-github-actions-and-automated-testing) | GitHub Actions and Automated Testing | High | Planned |
| [#65](PROJECT-STATUS.md#65-centralized-logging) | Centralized Logging | High | Planned |
| [#66](PROJECT-STATUS.md#66-full-immich-recovery-exercise) | Full Immich Recovery Exercise | Critical | Planned |
| [#67](PROJECT-STATUS.md#67-external-network-and-firewall-validation) | External Network and Firewall Validation | High | Planned |
| [#68](PROJECT-STATUS.md#68-vulnerability-scanning-and-remediation) | Vulnerability Scanning and Remediation | High | Planned |
| [#69](PROJECT-STATUS.md#69-advanced-ansible-configuration-management) | Advanced Ansible Configuration Management | High | Planned |
| [#70](PROJECT-STATUS.md#70-full-host-recovery-and-rebuilding) | Full Host Recovery and Rebuilding | High | Planned |
| [#71](PROJECT-STATUS.md#71-independent-infrastructure-monitoring) | Independent Infrastructure Monitoring | High | Planned |
| [#72](PROJECT-STATUS.md#72-linux-performance-and-capacity-analysis) | Linux Performance and Capacity Analysis | Medium | Planned |
| [#73](PROJECT-STATUS.md#73-identity-and-access-management-lab) | Identity and Access Management Lab | Medium | Planned |
| [#74](PROJECT-STATUS.md#74-it-service-desk-and-incident-management) | IT Service Desk and Incident Management | Medium | Planned |
| [#75](PROJECT-STATUS.md#75-dns-https-and-tls-certificate-management) | DNS, HTTPS and TLS Certificate Management | Medium | Planned |
| [#76](PROJECT-STATUS.md#76-automated-daily-homelab-health-report) | Automated Daily Homelab Health Report | High | Completed |
| [#77](PROJECT-STATUS.md#77-immich-re-upload-guard) | Immich Re-upload Guard | Medium | In Progress — local Prototype V0.1 |

### Approved implementation order

1. **#61** — SMART Disk Monitoring and Alerts (Completed December 14).
2. **#62** — Automated Configuration Backups.
3. **#64** — GitHub Actions and Automated Testing.
4. **#63** — Non-Immich Data Backup Coverage.

#61 and #76 are operationally verified complete (#76 portfolio case study published December 19); #62 is deployed and Pending Verification; #64 and #63 remain Planned. #77 began local development January 1, three days ahead of the original target; Prototype V0.1 is not deployed. Next: harden JSON persistence and test Prototype V0.2 in isolation. The master register includes each project's objective, dependencies, difficulty, estimated effort, no-cost resources, next step, completion gates and recruiting value.

## Historical milestones

**December 13, 2026: 36/60 — 60.0% overall** under the original 60-project structure. Software-first Phase 1 reached its defined-scope 36/36 completion without additional hardware spending. The 24 unfinished original hardware-dependent projects are preserved in the separate [Hardware Roadmap](HARDWARE-ROADMAP.md).

**At original Phase 2 approval (December 13):** The administrative inventory contained **75 unique projects**, comprising **51 software** and **24 unfinished hardware-dependent** records. **No combined inventory percentage replaces the primary software progress indicator**.

**December 14, 2026:** #61 verified complete; software progress **37/51 (72.5%)**, Phase 2 **1/15 (6.7%)**. No additional hardware spending.

**December 18, 2026:** #76 registered, increasing software scope to **52 projects** and Phase 2 to **16**; current software completion **37/52 (71.2%)**, Phase 2 **1/16 (6.3%)**, administrative inventory 76. No new completed project or spending.

**December 19, 2026:** #76 first scheduled report verified; **38/52 (73.1%)**, Phase 2 **2/16 (12.5%)**. #62 pending scheduled and final recovery verification; GPU and Immich v4 maintenance are tracked without duplicate credit.

**December 21, 2026: #77 Immich Re-upload Guard registered as Planned for January 2027; software scope expanded to 53, with 38 verified completions (71.7%), Phase 2 2/17 (11.8%). No implementation or new completion credit.**

**January 1, 2027:** #77 transitioned from Planned to In Progress after developer-reported local Prototype V0.1 and synthetic tests. [Day 1 journal](development/immich-reupload-day-01.md). Software completion remains **38/53 (71.7%)** and Phase 2 **2/17 (11.8%)**; no production deployment or completion credit.

## Verification and cost boundaries

- Historical project completion does not mean all host services remain healthy continuously; consult dated evidence.
- Planned projects have no verified implementation or completion dates. #61 and #76 have dated verification; #62 has deployment evidence but not completion.
- Hardware purchases and paid subscriptions remain unapproved.
- [Read actual project evidence and status](PROJECT-STATUS.md) · [Hardware-only dashboard](HARDWARE-ROADMAP.md) · [Recruiter-facing home](../README.md).

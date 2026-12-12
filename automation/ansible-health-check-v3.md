# Ansible Health Check V3 — sudo-rs Authentication Compatibility

**Evidence date:** December 8, 2026, 9:04 PM PST  
**Project:** #20 — Expansion of existing health/readiness checking  
**Status:** Working V3-compatible implementation verified in the personal homelab. The approved sanitized source was subsequently published under completed Project #60.

## Problem

The first V3 iteration combined the existing health dashboard and expanded readiness checks, but its attempt to use native Ansible privilege escalation via `become` and `-K` failed at the first privileged Docker task. Although YAML and Ansible syntax validation passed, execution timed out after **12 seconds** waiting for a privilege-escalation prompt.

The server was running **Ubuntu Server 26.04.1 LTS** with **sudo-rs 0.2.13**. Investigation identified a password-prompt compatibility problem between the attempted Ansible escalation path and the installed sudo implementation. Passing syntax validation did not demonstrate a working authentication path.

## Controlled change

Rather than enable passwordless sudo or replace sudo-rs, the implemented compatibility approach:

- Combined the earlier dashboard and expanded readiness checks into a single Ansible play.
- Reused the existing working interactive sudo authentication method.
- Reduced repeated credential prompts to **one per playbook execution**.
- Applied `no_log: true` to password-bearing Ansible tasks.
- Preserved V1, V2 and the unsuccessful initial V3 revision for comparison.
- Kept health checks read-only; no automatic service changes or application deployments.

**Verified working local playbook:** `homelab-health-check-v3-compatible.yml`. The approved [sanitized public playbook](ansible/homelab-health-check.yml) was published December 11 and its content independently verified against the original ZIP. This is not production execution of the sanitized version.

## Production result (December 8, 21:04 PST)

```text
Ansible tasks: 19 successful
changed=0
failed=0
unreachable=0
skipped=0
```

The resulting point-in-time infrastructure assessment was:

| Observed condition | Result |
| --- | --- |
| Production containers | 9 running |
| Root / photo / backup disks | 51% / 35% / 12% used |
| Available RAM | 4.2 GiB |
| Docker app updates / unknown checks | 0 / 0 |
| Failed systemd services | 0 |
| Ubuntu package updates | 20 available |
| Uptime Kuma | 7 UP, **1 UNKNOWN** |
| Reboot needed | No |
| Readiness assessment | **ATTENTION** |

**ATTENTION is not READY**: the scheduled patch-preparation result, UNKNOWN monitoring state, available Ubuntu updates and independent off-LAN remote access still required attention or verification.

## 120-minute sudo authentication cache — separate change

A dedicated user-specific sudoers configuration set a **120-minute** authentication timeout. Its syntax, root ownership, include-directory placement and *immediate* successful caching were verified. The **full 120-minute duration was not time-tested**.

Increasing the duration of cached privilege authorization reduces the frequency of prompts but extends the window during which previously authorized sessions may perform privileged operations. It is **a security tradeoff**, not a hardening improvement. Passwordless sudo was **not** enabled. Manual invalidation is available when the work session ends.

## What this demonstrates and what remains

The case documents debugging an execution failure beyond syntax checking, preserving authentication controls, and validating the updated code without changing production resources.

**Limitations:** The sanitized code is not yet posted; public-source syntax validation and production execution of the *original compatible version* are distinct checks. This report is based on recorded December 8 build handoff evidence, not a fresh SSH session.

Related: [V2 readiness architecture](ansible-health-check-v2.md), [original playbook](ansible-health-check.md), [source-publication project](../docs/PROJECT-STATUS.md).

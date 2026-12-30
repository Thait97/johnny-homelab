# Automated Daily Homelab Health Report — Project #76

**Status:** Operationally completed **December 19, 2026**; scheduled execution independently documented through the Build → Roadmap handoff.  
**First scheduled verification:** December 19, **7:00:00–7:00:22 PM PST**, duration **21.718 seconds**.  
**Project:** [#76 in the authoritative register](../docs/PROJECT-STATUS.md#76-automated-daily-homelab-health-report) · **Cost:** $0 additional spending.

## December 29 scheduled-service recheck

A manually triggered production health-report service completed at **20:05:37 PST**, with exit code **0**, during the maintenance verification. **Refreshed ntfy notification delivery was not independently confirmed** by the Build handoff. This is an operational follow-up, not evidence that the 90-day archive retention has already naturally expired. [Maintenance record](../maintenance/ubuntu-docker-maintenance-2026-12-29.md).

## Problem and objective

A manual Ansible health check that requires an available MacBook cannot reliably produce a fixed-time unattended evening report. The project moves scheduled **read-only** health assessment onto the Ubuntu production host while preserving the existing manual Ansible workflow. The goal is to surface a concise phone-readable health assessment with complete archived execution evidence, rather than to automatically repair or upgrade production systems.

## Verified production architecture

```text
Ubuntu production host
  systemd homelab-health-report.timer — daily 19:00 America/Los_Angeles
      |
      v
  homelab-health-report.service
      |
      +-- Local Ansible V3 health/readiness checks (19 tasks)
      |      +-- services and Docker / Immich availability
      |      +-- storage, backup and SMART health
      |      +-- scheduled jobs, monitors and failed units
      |      +-- other supported readiness observations
      |
      +-- Python summary/reporting implementation
      |      +-- classify findings (PASS / CAUTION / errors)
      |      +-- send concise phone notification
      |      '-- notification retry handling
      |
      '-- bounded local execution archive
             +-- 90-day configured retention
             '-- 512 MiB storage ceiling
```

This architecture is a **sanitized logical description** based on the supplied operator handoff, not a copy of production source, service definitions or notification URLs.

The automation executes on the **Ubuntu server**, with no requirement for a running MacBook. Systemd defines the recurring schedule and controls the execution lifecycle. Python formats the results and handles notification delivery. The project adds execution timeouts, protection against overlapping jobs, retry behavior for failed notification attempts, and archived logs. The original manual Ansible V3 playbook remains usable.

### Schedule, bounded logs and resource protection

- Scheduled daily for **7 PM Pacific** using the **America/Los_Angeles** timezone.
- Full execution output is archived locally for diagnosis.
- **90-day log retention is configured**; **no naturally aged 90-day expiration has yet been observed**.
- Archive storage budget is bounded at **512 MiB**.
- Timeout and single-instance protections reduce runaway or overlapping execution.
- Notification retries reduce—but do not eliminate—the risk of missed reports.
- Read-only observation does not authorize auto-remediation, package updates or reboots.

The exact implementation source, log filenames, timeout values and retry counts were not supplied in the handoff and are deliberately **not invented** here.

## Controlled test methodology

Verification included a **simulated failure notification** to exercise the reporting and error path. This establishes tested error visibility, **not** an induced disk failure, a real host outage, or proof that every possible notification failure is recoverable.

The project separately passed a **genuine production systemd schedule** instead of relying only on a manual invocation.

## December 19 scheduled acceptance evidence

| Measure | Verified result |
| --- | --- |
| Scheduled start | **7:00 PM PST** |
| Completion | **7:00:22 PM PST** |
| Elapsed runtime | **21.718 seconds** |
| Ansible tasks | **19/19 succeeded** |
| Changed tasks | **0** |
| Failed tasks | **0** |
| Systemd service exit | **0** |
| Phone notification | **Delivered on first attempt** |
| Docker | **9/9 running** |
| Uptime Kuma | **10/10 UP** |
| Failed systemd units | **0** |

**Overall health classification: CAUTION**, because the existing USB backup HDD already had a SMART warning. A CAUTION result is **not a failed scheduled job**: the monitoring ran correctly and reported a known risk. This is precisely why the report should distinguish system operation from underlying component condition.

These figures describe a **dated production verification**, not continuously observed live health.

## Operational value and limitations

This project demonstrates **unattended Linux administration**, Ansible reuse, systemd scheduling, Python output classification, notification reliability engineering and practical observability.

- The Ubuntu host must be available for same-host reporting to run. A total host or network failure may prevent notification. Independent infrastructure monitoring is separate future work.
- The report summarizes checks; it cannot guarantee that every service, drive or backup remains healthy between scheduled runs.
- First-run verification does **not** prove 90 days of history or actual automatic 90-day expiration.
- A healthy scheduled report does **not** clear the existing backup HDD caution.
- No production script, secrets, credentials or private URLs were provided for source publication; none are fabricated here.

## Related documentation

[Master project #76](../docs/PROJECT-STATUS.md#76-automated-daily-homelab-health-report) · [Ansible V3 health checks](ansible-health-check-v3.md) · [SMART monitoring #61](smart-disk-monitoring.md) · [Technical case studies](../docs/TECHNICAL-CASE-STUDIES.md) · [Software roadmap](../docs/SOFTWARE-ROADMAP.md).

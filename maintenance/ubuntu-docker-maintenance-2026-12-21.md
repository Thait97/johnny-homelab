# December 21, 2026 — Ubuntu, Immich and Pi-hole Maintenance

**Evidence checkpoint:** December 21, 2026, from the Homelab Build → GitHub Portfolio handoff dated December 22.  
**Scope:** Dated software update and operational verification, **not a new project completion claim or live health reading**.

## Controlled maintenance update summary

| Component | Prior version | Post-maintenance version | Reported result |
| --- | --- | --- | --- |
| Ubuntu APT | Five eligible packages | Five installed | Completed |
| Immich application | v4.0.0 | **v4.0.1** | Updated |
| Pi-hole Core | v6.6 | **v6.7** | Updated |
| Pi-hole Web | v6.6.1 | **v6.6.2** | Updated |
| Pi-hole FTL | v6.9 | **v6.9.1** | Updated |

This handoff does **not** supply the five individual APT package names, commands, upgrade logs, image digests or reboot logs. Do not infer or fabricate them.

## Post-maintenance verification snapshot

| Check | December 21 reported result |
| --- | --- |
| Docker containers | **9 running** |
| Uptime Kuma | **10/10 UP** |
| Remaining APT updates | **0** |
| Remaining Docker updates | **0** |
| Failed systemd services | **0** |
| Encrypted configuration backup | **Successful** (scope of final restoration not established by this statement) |
| Daily health report | **Successful** |
| Reboot required | **No** |

**Existing monitoring concerns remain:**

- **USB backup HDD:** SMART CAUTION with **20 previously known reallocated sectors**, even if its overall self-assessment says PASS. Replacement planning remains a priority, with hardware purchases on hold.
- **Root filesystem:** approximately **70% utilization** after maintenance; continue monitoring remaining free capacity.
- **Independent external remote access:** previously reported as **unknown** and not proven by this maintenance snapshot.

The reported successful configuration backup is **not by itself evidence that every final #62 acceptance criterion was met** (final isolated Mac restoration, full manifest, ciphertext comparison and specific failure boundary tests require separately supplied evidence). Defer to [the master register](../docs/PROJECT-STATUS.md#62-automated-configuration-backups) for #62's authoritative status.

## Related automated reviews — December 21

The existing [Burst Review, Screenshot Review and TikTok Review](../automation/album-automations-publication-readiness.md) reported **659 total album entries** (658 timeline, one archived, none trashed) at their December 21 snapshot. These are separate application automation observations, not evidence of file re-upload prevention.

## Safety and outstanding work

No new hardware spending, private configuration exposure, automatic production migrations or deletion procedures are authorized by this documentation. Any claim of server health after this dated checkpoint requires a fresh Build verification.

[Immich v4.0.0 migration history](immich-v4-upgrade-2026-12-19.md) · [Current architecture](../architecture/current-homelab.md) · [Open-source research initiative](../docs/OPEN-SOURCE-RESEARCH-DEVELOPMENT.md).

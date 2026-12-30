# December 29, 2026 — GHCR IPv6 Download Resets During OpenGym Update

**Classification:** Transient image-transfer connectivity issue.  
**Outcome:** Both required images downloaded, OpenGym deployed and infrastructure health checks passed. Manual user-data verification remains open.

## Failure pattern

During a planned OpenGym web/API update, several image pulls from **GitHub Container Registry** failed with **IPv6 TCP connection resets**. IPv4 and IPv6 endpoint probes initially returned HTTP responses; nevertheless full image downloads over the affected path continued failing, primarily for the API image. The web image was successfully downloaded sooner.

**An HTTP response proves that an endpoint was reachable at the probe time, not that long-lived image-layer transfer will succeed.** The evidence supports a connection-path/download reliability issue; it does not establish that IPv6 is globally defective or that GHCR itself was permanently unavailable.

## Scoped workaround

The operator applied a **temporary, hostname-specific IPv4 override** for the relevant container download endpoint:

1. Saved the existing hosts-file state.
2. Used a currently resolved IPv4 destination from DNS.
3. Scoped the override to the affected download hostname.
4. Arranged automatic hosts-file restoration through shell EXIT traps.
5. Retrieved the required images.
6. Restored and verified the original hosts-file state.

This is **historical incident evidence, not an installation command**. CDN endpoints and addresses may change; no raw host entries, private addresses, registry tokens or signed download URLs are published.

**Safeguards verified:**

- No persistent hostname override remained.
- No global IPv6 disablement.
- No firewall change.
- Prior image versions and application data were protected before deployment.

## Controlled OpenGym change

The operator retained rollback image tags, inspected persistent application storage and coach authentication directories, stopped the service for a consistent backup, created a validated compressed archive and checksum manifest, and then deployed the updated web/API images together.

**Post-update checks:** Both OpenGym containers healthy; OpenGym HTTP **200**; Immich API returned `pong`; Docker update checker found **0 remaining updates**; **9/9 Docker containers** running and **10/10 Uptime Kuma monitors** UP.

**Unverified:** A manual functional check of pre-existing OpenGym user data and account/coach-related workflows. HTTP and health probes do not substitute for application-level validation.

## Lessons and follow-up

- Distinguish **endpoint reachability** from **download throughput/reliability**.
- Use narrow, reversible interventions when a network path intermittently fails.
- Save and verify restoration of temporary configuration edits.
- Keep application rollback resources and backup evidence before image replacement.
- Recheck application data after the infrastructure appears healthy.

No new project completion credit or permanent networking configuration is claimed.

[December 29 maintenance report](../maintenance/ubuntu-docker-maintenance-2026-12-29.md) · [OpenGym in current architecture](../architecture/current-homelab.md) · [Technical case studies](../docs/TECHNICAL-CASE-STUDIES.md).

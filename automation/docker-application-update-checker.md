# Ansible Docker Application Update Checker — December 1, 2026

**Status:** Implemented; normal update-detection path and post-deployment verification completed. **Registry outage/failure-path testing remains open.**  
**Host:** Mac Ansible controller, inspecting the Ubuntu homelab.  
**Safety:** Read-only status collection; no automatic Docker deployment.

## Goal and integration

Extended the existing [Ansible health-check playbook](ansible-health-check.md) without replacing its original infrastructure checks. It now reports **APT updates separately from Docker application updates**, grouping related containers by application rather than counting each image as an individual application.

Historical local controller file layout (the approved sanitized code was subsequently published December 11):

```text
~/ansible-homelab/
  inventory.ini
  homelab-health-check.yml
  docker-update-check.py
```

Timestamped copies of the original playbook/helper were retained. The command remains:

```bash
ansible-playbook -i ~/ansible-homelab/inventory.ini ~/ansible-homelab/homelab-health-check.yml
```

## Status model

| Status | Meaning |
| --- | --- |
| **OK** | Running image matches checked registry image |
| **AVAILABLE** | Newer/different eligible image detected for current configured source |
| **STAGED** | Updated image downloaded locally but not yet deployed |
| **UNKNOWN** | Comparison could not be completed; do **not** treat as up-to-date |
| **PROTECTED** | Dependency intentionally excluded from update detection |

**Immich:** Eligible releases are official stable **patches within the installed major/minor series**. Major/minor changes, prereleases and downgrades are not automatically suggested. PostgreSQL and Valkey are intentionally **PROTECTED**, not updated or compared.

The checker uses Docker Hub and GitHub Container Registry metadata, architecture-specific manifest/configuration information, and staged-versus-running state. Rolling-tag comparisons detect differences to the **configured tag**, not every release published upstream.

## Digest reconciliation problem solved

Initially, staged Immich v3.4.2 images were incorrectly classified **AVAILABLE** because locally exposed image identifiers could not be compared directly to registry configuration digests with the host's **containerd snapshotter / overlayfs** image storage. Buildx's formatted configuration output also omitted a Healthcheck field.

The final approach uses:
1. Registry manifest and platform-specific digest inspection.
2. Image configuration digest retrieval.
3. Direct registry configuration metadata retrieval and SHA-256 validation.
4. Filesystem layer comparison.
5. Complete inspected configuration comparison, including health checks.

See [detailed case study](../troubleshooting/docker-containerd-image-digest-comparison.md).

## Verified December 1 results

- Two staged Immich **v3.4.2** images passed layer and configuration comparisons.
- Image comparisons transitioned from **AVAILABLE → STAGED → OK** after controlled deployment.
- The other four application groups transitioned from AVAILABLE to OK following their upgrades.
- **Five monitored Docker application groups: OK.** PostgreSQL and Valkey: **PROTECTED**.
- Final read-only Ansible check: **ok=14, changed=0, unreachable=0, failed=0, skipped=0, rescued=0, ignored=0**.
- Final counters: **APT updates 0**, **Docker app updates 0**, **UNKNOWN checks 0**.

These were **point-in-time results** around 9:25 PM PST. Registry outages, authentication failures, inconsistent metadata, and timeout/failure behavior still need controlled negative testing. No automatic container deployment or dependency upgrade was enabled.

## Skills and next action

**Skills:** Ansible, Python, Docker/OCI manifests, digest verification, registry authentication, platform-specific image comparisons, safe infrastructure reporting.

**Next action:** In a controlled test harness (without touching production containers), simulate a registry failure and confirm the checker reports **UNKNOWN/error**, retains valid previous evidence and exits without altering images or services.

## December 8 — Registry Failure-Path Testing Completed (#57)

**10/10 isolated tests passed**, covering the normal baseline, simulated timeouts, connection errors, unavailable registries, HTTP 503, safe **UNKNOWN** outcomes (including aggregate reporting), checks of unaffected application groups and recovery once the simulated failure cleared.

These were **software-level failure simulations**, not a production network disconnection. Original source and production containers were preserved. A complete before-and-after image inventory was **not** recorded, so do not claim exhaustive image identity proof.

[Detailed test report](../troubleshooting/docker-registry-failure-testing-2026-12-08.md)

## December 11 — Sanitized Source Published

The [Docker update-checker source](python/docker-update-check.py) and [Ansible orchestration](ansible/homelab-health-check.yml) were published from the approved six-file ZIP and independently matched using Git blob hashes. The checker contains the December 11 GHCR registry reliability improvement. The sanitized code was syntax checked, but no production execution of these published copies was performed as part of GitHub publication.

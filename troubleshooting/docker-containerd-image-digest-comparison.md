# Docker Image Digest Comparison with containerd Snapshotter — December 1, 2026

**Status:** Normal comparison path fixed and verified; failure paths still require testing.  
**Environment:** Docker Engine **29.10.1**, overlayfs, containerd snapshotter, Mac-controlled Ansible.

## Symptoms

While implementing an application-level Docker update checker:

- Jinja template syntax conflicted with Docker's Go-template syntax.
- Ansible privilege escalation hit authentication errors and timeouts.
- Unprivileged Docker access was denied.
- Previously downloaded **Immich v3.4.2** images were mislabeled **AVAILABLE**, rather than **STAGED**.

## Diagnosis

- Reused the existing Ansible **sudo authentication workflow**, avoiding a risky server-permission change.
- Confirmed Docker's storage backend uses the containerd snapshotter and overlayfs.
- Determined that local Docker image identifiers were not directly equivalent to the remote registry configuration digests in this environment.
- Found Buildx's formatted configuration output omitted the **Healthcheck** field, so an incomplete configuration comparison could produce misleading results.

## Fix — compare the correct objects

1. Inspect the registry manifest and the correct platform-specific image digest.
2. Retrieve image configuration metadata directly from Docker Hub/GHCR.
3. Validate the downloaded registry configuration object's **SHA-256**.
4. Compare filesystem layer digest sequences.
5. Compare the full inspected image configuration, including **health checks**, not only Buildx formatted output.
6. Distinguish a locally prepared new image from the image currently used by a running container.

This approach is implemented in the [read-only Docker application update checker](../automation/docker-application-update-checker.md). No raw authentication headers, credentials, tokens, full private container inspection dumps or environment files are included.

## Verified comparison

| Check | Immich server v3.4.2 | Immich machine-learning v3.4.2 |
| --- | ---: | ---: |
| Filesystem layers | **26** | **11** |
| Layer comparison | PASS | PASS |
| Registry configuration digest/integrity | PASS | PASS |
| Full configuration comparison | PASS | PASS |
| Healthcheck present | PASS | PASS |

The checker moved from falsely reporting AVAILABLE to **STAGED** after corrected local/registry equivalence checks, and **OK** following the controlled deployment of v3.4.2. Other monitored application groups also reported OK after their updates.

## Remaining limitations

- Test registry outage, authentication failure, timeouts and metadata inconsistency.
- Rolling tags are compared against configured references; this is **not a universal new-release discovery feed**.
- Immich remains stable patch-only and PostgreSQL/Valkey remain excluded.
- A successful OCI content comparison does **not** by itself prove the application UI, monitors, notifications or database restore works.

## Lessons

OCI manifests, local image IDs, config digests and layer data represent different objects. Reliable update reporting requires architecture-aware content comparison, explicit missing-data states, and permission-safe execution—not string matching of unrelated hashes.

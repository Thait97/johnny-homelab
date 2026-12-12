# Homelab Infrastructure Automation

An Ansible and Python automation toolkit developed
to monitor, maintain, and assess the operational
readiness of a Linux-based homelab.

## Features

- Linux system health monitoring
- Storage utilization and mount verification
- Individual Docker container health checks
- Docker registry and image digest comparison
- SHA-256 image configuration integrity verification
- Immich patch-only release detection
- Systemd maintenance timer monitoring
- Backup freshness and completion verification
- Uptime Kuma heartbeat monitoring
- Tailscale backend verification
- Pending operating system updates
- Production readiness classification

## Architecture

Ansible runs from a management workstation and
connects to the Linux server through SSH.

Python helpers execute diagnostic checks and
return structured JSON results to Ansible.

The playbook consolidates these results into
a human-readable infrastructure health dashboard.

## Repository Structure

| File | Purpose |
| --- | --- |
| ansible/homelab-health-check.yml | Main orchestration playbook |
| ansible/inventory.example.ini | Sanitized example inventory |
| python/docker-update-check.py | Docker image update detection |
| python/homelab-readiness.py | Infrastructure readiness checks |

## Prerequisites

- Ansible on the management workstation
- Python 3 on the managed Linux server
- SSH key authentication
- Authorized sudo access
- Docker Engine and Buildx
- Systemd
- Tailscale
- Uptime Kuma with a compatible SQLite schema

The backup verification checks also depend on
separately installed site-specific backup scripts
and completion records.

Container names, storage paths, timers, monitor
names, and thresholds are example configuration
values that must be adapted to each environment.

## Configuration

Copy the example inventory:

    cp ansible/inventory.example.ini ansible/inventory.ini

Replace the documentation-only IP address and
example username with your authorized server details.

Do not commit the resulting private inventory.

## Safe Offline Validation

From the automation directory:

    python3 -m py_compile python/docker-update-check.py
    python3 -m py_compile python/homelab-readiness.py

    ansible-playbook -i ansible/inventory.example.ini \
      ansible/homelab-health-check.yml --syntax-check

These checks validate syntax without connecting
to the managed server.

## Running the Health Check

After adapting the configuration and reviewing the
scripts on an authorized test environment:

    ansible-playbook -i ansible/inventory.ini \
      ansible/homelab-health-check.yml

The playbook requests the sudo password interactively.

## Readiness Classification

- READY: All evaluated checks pass.
- ATTENTION: Warnings or unverified conditions exist.
- NOT READY: One or more critical checks fail.

External connectivity requires independent testing.
The Tailscale backend status alone does not prove
remote accessibility.

## Security and Operational Safety

- No hardcoded credentials
- No automatic application deployment
- No automatic Docker image pulling or pruning
- No automatic APT upgrades
- No automatic container restarts
- Read-only Uptime Kuma SQLite access
- PostgreSQL and Valkey excluded from update detection
- Interactive password prompt with protected task logging
- Production infrastructure details excluded or generalized

## Compatibility

The single-play authentication workflow addresses
a password-prompt compatibility issue encountered
with Ansible and sudo-rs on Ubuntu 26.04.

The original implementation was preserved while
a compatible version was developed and tested.

## Validation Evidence

The production version was successfully tested
on December 8, 2026.

- 19 successful Ansible tasks
- Zero reported changes
- Zero failed tasks
- Zero unreachable hosts
- Nine running production containers

The sanitized portfolio version has been checked
for syntax. Production testing applies to the
original implementation, not every environment.

## Technical Limitations

The toolkit assumes specific container names,
registry conventions, systemd services, storage
mounts, backup dependencies, and database schemas.

Registry access, API rate limits, and unsupported
image platforms may produce UNKNOWN results.

This toolkit is a diagnostic aid rather than
a replacement for independent recovery testing
or comprehensive infrastructure monitoring.

## December 11, 2026 — Registry Reliability Improvement

Resolved a GitHub Container Registry manifest inspection
failure by using raw manifest retrieval, platform-specific
digest selection and SHA-256 integrity verification.

Added targeted IPv4 registry requests with bounded retries,
without changing the host's network configuration.

Production validation:
- 19 successful Ansible tasks
- Zero failed or unreachable tasks
- Nine running production containers
- Zero unknown Docker update checks
- No automatic application upgrades

The sanitized portfolio version passed Python and Ansible
syntax validation. An automated sensitive-information scan
reported zero findings across six publication files.

Production validation applies to the original deployment.
The sanitized examples require environment-specific configuration.

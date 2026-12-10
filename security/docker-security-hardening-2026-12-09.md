# Docker Security Hardening — December 9, 2026

**Roadmap Project #22:** Completed — **10/10 scoped completion gates passed**.  
**Verification:** December 9, 2026, 8:38 PM PST.  
**Scope:** Docker service exposure, Portainer hardening, protected rollback, firewall persistence and post-change checks for a personally operated Ubuntu homelab.

## Situation and risk assessment

The server runs nine production Docker containers. Prior read-only reviews examined container privilege flags, Docker socket access, exposed services, host firewall rules, AppArmor/seccomp behavior and operational access. The initial December 9 assessment identified **no privileged containers**. Docker socket access remained a material security consideration: access to the daemon can permit host-level operations even without an exposed TCP API.

The operating goal was to reduce avoidable management exposure without risking existing application data or losing rollback options.

## Controlled implementation

| Control | Verified result |
| --- | --- |
| Docker API TCP listeners | No listeners on **2375/2376** identified |
| Host firewall | **IPv4 and IPv6 rules persisted** following controlled reboot |
| Portainer CE | **2.45.4 → 2.45.5** |
| Docker image reference | Updated Portainer image **pinned to an exact digest** |
| Unused Portainer port | **8000 removed** |
| Management access | **HTTPS port 9443 retained** |
| Configuration recovery | Portainer configuration backup verified |
| Data persistence | Independent production Portainer data volume retained |
| Rollback protection | Stopped rollback containers and image references preserved |
| Authentication / management | Login and Docker management access passed |

The relevant previous [security audit](audit-2026-11-10.md) remains as historical evidence; this document covers the later scoped production maintenance.

## Verification

After the controlled Portainer upgrade and Ubuntu security maintenance/reboot:

- **Nine** production containers running.
- **Eight Uptime Kuma monitors UP**.
- **19 Ansible health-check tasks passed**.
- **Zero failed systemd services**.
- Remote management from the Mac to **HTTPS 9443** succeeded.
- Removed port **8000** refused connection.
- Photo and backup mounts, backup prerequisites and maintenance schedules remained intact.
- Post-reboot IPv4/IPv6 firewall persistence was confirmed.

The handoff recorded **10/10 project gates passed** at 20:38 PST. These are dated operator-observed results, not independent real-time monitoring or a penetration test.

## Residual considerations

- **Docker daemon socket:** An authorized service with socket access may hold broad control over the host. Review its necessity, exposure and permissions separately; absence of TCP listeners alone does not eliminate this risk.
- **TLS browser trust:** HTTPS on 9443 does not automatically mean browsers trust the certificate. Validate certificate chain/hostname/trust separately; do not suggest disabling warnings as a permanent fix.
- **Off-LAN validation after the reboot:** Local/Mac management connectivity was checked, but **fresh post-reboot off-LAN verification** was not included in this completion report.
- **Service isolation and security posture:** No claim is made that every container, dependency, software version or network trust boundary is independently hardened or tested against attack.
- **Rollback and backups:** Preserved resources must be periodically checked; their presence is not, alone, proof that every rollback path will succeed.

**Conclusion:** Project #22 completed for its defined ten management-exposure and controlled-upgrade gates; remaining risk assessments are follow-up maintenance work, not proof of universal security.

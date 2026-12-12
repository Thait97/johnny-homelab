# Portfolio evidence — December 11, 2026

Project #53. Sanitized evidence selected from existing case studies and Build-session terminal screenshots. The tables are transcriptions/summaries, not raw terminal logs or independent live monitoring. Personal identifiers, network addresses, drive identifiers, credentials and private media are omitted.

## 1. Representative Immich disaster recovery

[Original dated recovery report](../troubleshooting/immich-disaster-recovery-2026-12-01.md)

December 1: isolated PostgreSQL restore, 85 public tables, eight extensions; ten original images physically restored. All ten filesystem SHA-256 comparisons and all ten authenticated API download checksum comparisons matched. Production storage was not modified. Full-library, video and external-library recovery were not tested.

## 2. Ansible infrastructure automation

[Ansible V3 case study](../automation/ansible-health-check-v3.md) · [Published playbook](../automation/ansible/homelab-health-check.yml)

December 11, 21:12 PST — production health-check screenshot transcription:

| Metric | Result |
| --- | --- |
| Ansible recap | ok=19, changed=0, unreachable=0, failed=0 |
| Running production containers | 9 |
| Uptime Kuma monitors UP | 8 |
| Recent maintenance heartbeat checks | 3 passed |
| Failed systemd services | 0 |
| Available APT updates | 0 |
| Docker application updates / unknown checks | 0 / 0 |
| Root / photo / backup filesystem utilization | 51% / 34% / 12% |
| Tailscale | Operational |
| Reboot required | No |
| Overall readiness | ATTENTION — independent off-LAN connectivity test required |

Production verification applies to the original local implementation, not a live execution of the published sanitized copy. Docker update results are limited to configured application targets and exclude protected database/cache services.

## 3. Docker registry troubleshooting

[Docker checker design](../automation/docker-application-update-checker.md) · [December 8 isolated failure tests](../troubleshooting/docker-registry-failure-testing-2026-12-08.md) · [Published Python checker](../automation/python/docker-update-check.py)

December 11: Immich and OpenGym returned UNKNOWN. Diagnostic tests of four GHCR images showed that raw manifest retrieval succeeded for all four while formatted manifest inspection failed for all four. A revised candidate used raw manifest retrieval, platform-specific selection and SHA-256 integrity verification; targeted IPv4 token/config retrieval with bounded retries was also retained. Candidate live testing returned zero UNKNOWN results; the subsequent production Ansible run confirmed zero UNKNOWN and zero available application updates within policy. No application image deployment was needed for this checker repair.

The exact underlying cause of the formatted inspection failure was not independently established. The earlier ten isolated failure tests are historical December 8 evidence, not a claim that the full suite was rerun December 11.

## Evidence boundaries

No raw screenshots, personal photos, private infrastructure identifiers or secrets are published here. These dated summaries complement the detailed linked reports; they do not guarantee current server health or complete disaster recovery.

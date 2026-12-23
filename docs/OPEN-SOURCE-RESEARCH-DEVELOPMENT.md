# Open Source Research & Development — Discovery Program

**Established:** December 22, 2026  
**Status:** Active research and opportunity discovery; this document is **not** evidence of new software implementations or public contributions.  
**Related master register:** [Software Roadmap](SOFTWARE-ROADMAP.md).

## Purpose

The homelab portfolio already documents deployment, maintenance, incident response, monitoring, recovery and automation. This initiative adds a deliberate path toward **identifying real user problems**, evaluating existing projects, designing generalizable solutions and ultimately publishing tested tools or contributing upstream.

**Research scope:** Immich, Pi-hole, Uptime Kuma, Docker/Compose, Portainer, Tailscale, TrueNAS, Jellyfin, Ansible and other relevant open-source software. Do not restrict discoveries to installed services.

## Discovery and decision workflow

```text
User problem or repeated homelab friction
          |
          v
Review upstream issue history, documentation,
existing fixes and release/PR status
          |
          v
Assess impact, recurrence, feasibility,
security, license and maintenance burden
          |
     +----+-----+
     |          |
  Official     Gap remains
  solution      |
     |          v
  Adopt/test  Propose upstream contribution
     |       or independent extension
     |          |
     +----------+
          |
  User and Roadmap approval
          |
  Isolated implementation, tests, documentation
          |
  Security/license review and controlled release
```

Do not create a new project ID, modify the 53-project denominator, announce a release, or deploy an experimental tool merely because an interesting issue was found. Only the Roadmap chat authorizes changes to its **single authoritative register**.

## Research roles and operating model

- **Open Source Research & Development chat:** community feedback, gap assessment, upstream status, compatibility, proof-of-concept feasibility and development options.
- **Homelab Build:** approved testing, implementation and production validation.
- **Homelab Roadmap:** prioritization, stable project IDs, verification gates and status counts.
- **GitHub Portfolio:** sanitized documentation, evidence, code/release publications following approval.
- **Buying/Research and Rack Design:** hardware decisions and physical design, separate from software completion.

An **Open Source Project Scout** recurring research task has been activated on Mondays. Its findings are **candidates only**, not automatic Roadmap additions; independently confirm upstream activity before acting.

## Current research examples

**Immich Re-upload Guard (#77):** Two controlled deletion/re-upload experiments reproduced the same file checksum under a new asset ID. [Research and feasibility record](immich-reupload-guard-research.md). This is **Planned** with a January 4, 2027 target for feasibility research; no source released.

**Immich album-review community tools:** Burst Review V2, Screenshot Review and TikTok Review already operate internally, but publicly distributable packaging requires code sanitization, installation documentation, tests, version support, licensing and safe isolated trials. [Publication readiness assessment](../automation/album-automations-publication-readiness.md).

## Project opportunity evaluation rubric

For each lead record: exact upstream URL, report date, affected version, reproducible behavior, real-world impact, workaround, official release/PR status, architectural constraints, test feasibility, security/privacy risk, licensing constraints, expected maintenance load and a clear yes/no recommendation.

Compare at least three paths: **use an official fix, contribute upstream, or create an independent tool**. Favor upstream fixes when they fully solve the need and reduce maintenance burden.

## Portfolio and ethical boundaries

Only claim public contributions when a verifiable commit, issue, PR, release or published repository exists. Only claim implemented features with actual test evidence. Protect private infrastructure information, user images and API credentials.

The aim is professional growth in Linux administration, software engineering, automated testing, technical communication and open-source collaboration—not inflated project totals.

[Master roadmap](PROJECT-STATUS.md) · [Immich Re-upload Guard](immich-reupload-guard-research.md).

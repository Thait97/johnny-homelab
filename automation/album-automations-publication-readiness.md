# Immich Album Automation Suite — Community Publication Assessment

**Checkpoint:** December 22, 2026  
**Status:** **Three internal tools operational; no public standalone release approved or completed.**

## Existing production workflows

The current homelab operates custom review automation for three categories:

| Tool | Current internal function | Community distribution |
| --- | --- | --- |
| [Burst Review V2](immich-burst-review.md) | Identifies and organizes likely burst photo sequences for review | Not approved |
| [Screenshot Review](screenshot-review-verification-2026-12-08.md) | Identifies and organizes screenshots for review | Not approved |
| TikTok Review | Identifies and organizes TikTok video items for review | Not approved |

These tools manage/organize **assets already present** in Immich. They do **not** solve recurring uploads of intentionally deleted originals. That is separately proposed as [Project #77](../docs/immich-reupload-guard-research.md).

### December 21 production album snapshot

| Album | Total | Timeline | Archived | Trashed |
| --- | ---: | ---: | ---: | ---: |
| Burst Review | **93** | 93 | 0 | 0 |
| Screenshot Review | **435** | 434 | 1 | 0 |
| TikTok Review | **131** | 131 | 0 | 0 |
| **Combined** | **659** | **658** | **1** | **0** |

The numbers are the operator's **December 21 verification snapshot**, not live counts. They support that the albums existed and had the stated organization; they do **not** alone demonstrate portability to other Immich installations.

## Potential community release milestones

1. **Source authorization and privacy review:** inventory all files, dependencies and endpoints; remove personal paths, tokens, access keys, IDs and private server configuration; scrutinize logging.
2. **Installable configuration:** use environment variables or validated sample configuration, documented required permissions, least-privilege accounts and safe defaults.
3. **Supported versions:** define compatible Immich server/mobile API versions, database assumptions and behavior on upgrades (including v4 changes).
4. **Automated tests:** safe dummy fixtures; mocked authentication/errors; idempotency, retries, archive and album behavior; negative tests for accidental deletion or trashing.
5. **Release design:** install/update/rollback steps, Docker/Compose or systemd examples where appropriate, README, troubleshooting, contribution and vulnerability-report instructions.
6. **License and provenance:** select a license for eligible original code, review copied upstream or third-party material and retain attribution.
7. **External trial:** validate the public packaging in a separate test environment, with no reliance on Johnny's production server or real photos.
8. **Explicit approval:** obtain approval for a repository/publication and review release quality before publishing.

**Nothing in this plan creates, publishes or licenses source code.** Existing GitHub examples are not necessarily the complete production implementations; do not publish unreviewed private scripts.

## Release decision

Determine whether the three tools should be published as a **single suite with independent modules** or separate repositories based on shared dependencies and actual test coverage. Document duplicate handling and user-data safety first; if dependent on undocumented Immich database internals, disclose the upgrade/compatibility risk.

**Value:** Demonstrates a move from privately operated maintenance scripts to generalizable, tested and maintainable open-source utilities, but this remains a future opportunity.

[Open-source research initiative](../docs/OPEN-SOURCE-RESEARCH-DEVELOPMENT.md) · [Software roadmap](../docs/SOFTWARE-ROADMAP.md).

# Immich Re-upload Protection — Development Day 1

**Project:** #77 — Immich Re-upload Guard (working independent software name: Immich Re-upload Protection)  
**Date:** January 1, 2027 · **Local development session:** 11:46 AM–2:52 PM PST (**3 hours, 6 minutes elapsed**)  
**Milestone:** Local Prototype V0.1 · **Status:** **In development — not released, deployed or integrated with Immich**  
**Evidence:** January 1 Build → GitHub Portfolio handoff. Local commit and test results are **developer-reported evidence**, not independently fetched from the unpublished local repository.

## Objective and background

Controlled December 2026 tests demonstrated that HEIC/PNG content intentionally permanently deleted in Immich could return through mobile backup with **the same content checksum but a different server asset ID**. The project explores retaining intentional-deletion checksums across restarts so a future, safe integration can recognize a previously excluded file. This is **separate from** Burst Review, Screenshot Review and TikTok Review, which curate existing albums rather than control re-upload eligibility.

The December research study closed on January 1 around **11:35 AM PST**, preceding development work.

### Final research snapshot — January 1

| Review album | December 18 baseline | January 1 members | Reported same-content / new-ID matches |
| --- | ---: | ---: | ---: |
| Burst Review | 93 | 101 | 93 |
| Screenshot Review | 418 | 474 | 418 |
| TikTok Review | No baseline | 158 | Not measured |
| **Total** | **511** | **733** | **511** |

**Methodological caution:** The count of 511 persisted across the recorded December 22–January 1 comparisons, but the previous read-only query counted matching current records and did not independently prove a one-to-one replacement of every original entry. The January 1 handoff does not supply a completed uniqueness/cardinality audit. This study supports a reproducible behavior and proposed tool; it does **not** conclusively establish the underlying upstream Immich fault.

[Research methodology and earlier observations](../immich-reupload-guard-research.md).

## Local development environment

A separate Git repository and Python virtual environment were initialized on a **MacBook Air M2**. The developer used Visual Studio Code and Git to work through the initial API-free prototype. The actual local repository, original source files, test fixtures and raw CSV evidence **remain private and unpublished**.

**Development components:** Python standard-library checksum set operations, JSON-based persistent storage, isolated temporary directories for testing, and local Git history. No external Python packages were required for this stage.

### Implemented local functions

| Function | Verified intended responsibility |
| --- | --- |
| `load_deleted_checksums()` | Load recorded checksum exclusions from JSON storage. |
| `detect_reupload()` | Detect whether a candidate checksum matches recorded exclusions. |
| `save_deleted_checksums()` | Persist checksum history to JSON. |
| `register_deleted_checksum()` | Add a checksum to the exclusion set. |
| `unregister_deleted_checksum()` | Remove a checksum from the exclusion set to allow a reversal. |

**Scope boundary:** These are checksum-history utilities, **not** an Immich API hook, server-side upload interceptor, mobile backup control or automatic file-deletion mechanism. JSON persistence was demonstrated locally, but hardened atomic writes, validation, concurrency safety and user isolation still require engineering.

## Test evidence — synthetic data only

| Acceptance item | Day 1 report |
| --- | --- |
| Automated test functions | **5/5 PASS** |
| Assertions | **10/10 PASS** |
| File-system test isolation | Temporary test directories |
| External packages | None required |
| Production images used | **No** |
| Production Immich modified | **No** |
| Git working tree after session | **Clean** |

The developer participated directly in function design, implementation, testing and debugging. These tests support **local checksum utility behavior** and do **not** prove preservation of user deletion intent, correct live upload rejection or production readiness.

### Local Git history (unpublished)

| Local commit prefix | Recorded change |
| --- | --- |
| `157b3a7` | Initialize project environment and Git exclusions |
| `a35995d` | Reusable Boolean checksum detection |
| `b56148e` | Checksum registration and unregistration |
| `1c16522` | Automated tests for the five core functions |

These are **unpublished local commit prefixes**. They are not GitHub portfolio publication commit hashes and cannot currently be opened on GitHub.

## Next technical milestones

1. Define checksum format validation, malformed JSON handling and safe recovery from corrupt files.
2. Implement **atomic JSON writes** and test interruption/partial-write scenarios.
3. Design **account-scoped exclusion records**, deletion intent capture and safe unregistration.
4. Recheck upstream Immich changes and identify genuinely supported interfaces.
5. Develop safe API integration in a separate test environment, avoiding production DB schema changes.
6. Verify new, legitimate photos continue to back up and excluded content cannot silently produce false backup-success status or endless retry loops.
7. Add dry-run, logging, rollback and user-facing diagnostics.
8. Decide on license and separate repository/public release **only after** architecture, security and test verification.

**Engineering completion estimate:** ~**28%**, explicitly a **subjective personal estimate** rather than a formula derived from passed milestones. Operational/project-register completion remains **zero until the full acceptance gates pass**.

## Production and publication safeguards

- No Immich containers, databases, media, iPhone originals or existing album automations were changed on Day 1.
- No integration, upload prevention, server-side filtering or real-media testing occurred.
- No private checksums, source code, raw photos/CSV, credentials, API tokens or account identifiers are published.
- The independent repository remains **local and unpublished**; there is no public release or fixed launch date.
- The historical January 4 target was **superseded by the actual January 1 development start**, not by a production deployment.
- This portfolio journal is a **sanitized milestone report**, not the software itself.

**Portfolio skills evidenced:** Independent Python development, deterministic unit tests, JSON persistence, Git commits, source isolation, incremental debugging, and honest specification of incomplete functionality.

[Master project #77](../PROJECT-STATUS.md#77-immich-re-upload-guard) · [Research report](../immich-reupload-guard-research.md) · [Software roadmap](../SOFTWARE-ROADMAP.md).

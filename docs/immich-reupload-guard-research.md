# Immich Re-upload Guard — Problem Investigation and Feasibility Plan

**Research checkpoints:** December 22, December 29, 2026 and January 1, 2027  
**Roadmap project:** [#77 — Immich Re-upload Guard](PROJECT-STATUS.md#77-immich-re-upload-guard)  
**Status:** **Research closed and local checksum prototype V0.1 begun January 1; not integrated, publicly released or deployed.**  
**Original target:** January 4, 2027; local prototype development actually began January 1. **Difficulty:** 9/10 from the December 22 Build handoff. **Initial effort:** 12–22 hours (Build estimate); the earlier Roadmap entry lists 6–10 hours subject to feasibility. Estimates need reconciliation before committing to a delivery plan.

## Problem

When an asset is intentionally **permanently deleted from Immich**, but the original file remains on an iPhone in an enabled backup library, the mobile backup may upload the exact same content again. The returned item can have a **new Immich asset ID**, so simply remembering the old asset ID cannot reliably identify the previously excluded content.

The desired behavior is **not** to delete the phone's original, silently stop all backups, or force the user to archive unwanted photos indefinitely. The desired behavior is an explicit, reversible way to keep deliberately excluded content out of Immich while allowing legitimate new photos and videos to back up normally.

## December 22–29 — Read-only longitudinal album comparison

This is an **extension of the original December 20–21 controlled HEIC/PNG experiment**, not a claim that the proposed Re-upload Guard software has been built.

### December 18 original comparison baseline

| Album | Original entries |
| --- | ---: |
| Burst Review | **93** |
| Screenshot Review | **418** |
| **Original total** | **511** |

TikTok Review did not have a matching original comparison baseline, so new TikTok album entries cannot be classified using the same December 18 sample.

### Six read-only recorded observations

| Date (2026) | Burst | Screenshot | TikTok | Combined album memberships | Matching current entries* |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dec 22 | 93 | 447 | 132 | **672** | **511** |
| Dec 23 | 93 | 447 | 133 | **673** | **511** |
| Dec 25 | 101 | 459 | 140 | **700** | **511** |
| Dec 26 | 101 | 462 | 148 | **711** | **511** |
| Dec 27 | 101 | 464 | 149 | **714** | **511** |
| Dec 29 | 101 | 468 | 152 | **721** | **511** |

*The provided research script reports the number of **current matching album entries whose checksum is in the original comparison set and whose asset ID differs**, not proof of an independently verified unique replacement for **every one** of the 511 historical records.*

**Calculated comparisons:**

- December 29 Burst + Screenshot = **101 + 468 = 569** current entries.
- **569 − 511 = 58** additional entries outside the reported matching count; this is a count difference, **not a proof that all 58 are distinct newly uploaded photos**.
- Combined album memberships increased **721 − 672 = 49** between December 22 and December 29.
- All six runs reportedly completed as **read-only** comparison operations; no asset deletion, album changes or production database writes were authorized.

### Method and evidence ceiling

Python reads the original CSV baseline and compares it with PostgreSQL-backed Immich album membership, server asset IDs and content checksums. The database query was run with **read-only transaction settings**. Only aggregate counts are published here; raw checksums, personal filenames, asset IDs, database connection details and credentials are excluded.

The current procedure can overstate one-to-one baseline coverage if multiple current entries share a checksum or if an original ID remains active elsewhere. Before publishing a claim such as "100% of the original photos were re-uploaded," independently verify **unique original/current checksum counts, one-to-one join cardinality, duplicate-match cases, original asset existence, and content outside these albums**. The observed 511 count should be phrased as **511 matching current entries** until that audit is complete.

### Development direction as of December 29

The working name in the latest Build handoff is **Immich Re-upload Protection**; the authoritative Roadmap ID remains **#77 — Immich Re-upload Guard**. These are **names for the same proposed workstream, not two separate projects**.

**Planned start:** **January 4, 2027, 7:00 PM PST**. This is a research/development target, **not a guaranteed release date**.

Proposed steps: upstream compatibility review, requirements and reversible checksum registry design, read-only Python prototype, automated isolated tests, assessment of true upload prevention versus post-upload detection/remediation, dry-run and rollback controls, documentation, and potential independent open-source release after separate approval.

**No live upload filter, server-side prevention, private database schema change, photo deletion or public repository creation has been established.** Protect iPhone originals and existing album automations.

## January 1, 2027 — Final research checkpoint and prototype transition

The research comparison period closed at approximately **11:35 AM PST**, before local independent Python development started at **11:46 AM**.

| Review album | December 18 baseline | January 1 members | Reported content-match / changed-ID count |
| --- | ---: | ---: | ---: |
| Burst Review | 93 | 101 | **93** |
| Screenshot Review | 418 | 474 | **418** |
| TikTok Review | No baseline | 158 | Not measured |
| **Total** | **511** | **733** | **511** |

The number of matching current records remained **511** during repeated observations from December 22 through January 1. **This is not an independently verified one-to-one map of all historical asset records**, as discussed in the methodology limitations above. These experiments also do not conclusively establish an upstream Immich software defect.

**Development status update:** The original January 4 start target was superseded by an actual **January 1 local Python prototype session**. Five checksum functions, JSON persistence and synthetic test coverage were reported, but **no Immich integration or prevention feature exists yet**. Details: [Day 1 development journal](development/immich-reupload-day-01.md). The underlying independent Git repo remains local and unpublished; licensing and a public release are still undecided.

## Controlled reproductions — December 20–21, 2026

The operator conducted controlled HEIC and PNG deletion/archiving comparisons:

| Local test asset | Controlled action | Observed server behavior |
| --- | --- | --- |
| `IMG_9074.HEIC` | Permanent deletion | **Re-uploaded**, with a **different asset ID** |
| `IMG_9075.HEIC` | Archive control | **Original asset ID retained** |
| `IMG_9081.PNG` | Permanent deletion | **Re-uploaded**, with a **different asset ID** |
| `IMG_9080.PNG` | Archive control | **Original asset ID retained** |

**Checksum observation:** The re-uploaded files retained their original content checksums even though their server asset identifiers changed. Thus, **content identity was preserved, asset identity was not**. These checks demonstrate the reproducible symptom on the tested setup; they do **not** establish every code path involved, prove feasibility of intercepting uploads, or identify the cause of all historic duplicates.

Only sanitized test filenames are shown. Actual asset IDs, private user identifiers, checksum values, tokens and photo contents are intentionally omitted.

## Relationship to existing album automation

| Existing tool | Operational function | What it does not currently solve |
| --- | --- | --- |
| Burst Review V2 | Find/organize likely burst photos into review workflows | Prevent uploads of intentionally deleted content |
| Screenshot Review | Find/organize screenshot assets in Immich | Remember a deleted original across future new asset IDs |
| TikTok Review | Find/organize TikTok video assets | Control mobile backup upload eligibility |

**December 21 album-state snapshot** (dated verification, not live):

| Review album | Total | Timeline | Archived | Trashed |
| --- | ---: | ---: | ---: | ---: |
| Burst Review | 93 | 93 | 0 | 0 |
| Screenshot Review | 435 | 434 | 1 | 0 |
| TikTok Review | 131 | 131 | 0 | 0 |
| **Total** | **659** | **658** | **1** | **0** |

These tools **curate existing assets**. Re-upload Guard would need to maintain **intentional-exclusion state**, distinguish newly uploaded content, and safely enforce or communicate exclusions. Deployment must not interfere with any existing album workflow.

## Conceptual architecture — unproven integration

```text
iPhone mobile backup attempt
             |
             v
   [Potential supported integration point — NOT ESTABLISHED]
             |
    Compare content identity against
  authenticated, account-scoped exclusion registry
            / \
           /   \
  Previously     New legitimate
  excluded       content
     |              |
  Prevent new    Continue normal
  server copy    Immich backup
     |
  Explicit, reversible exclusion + audit trail
```

**This is a design goal, not a working proxy, Immich plugin, upload interception layer or validated API.** Content checksums alone cannot prove intentional deletion. A safe solution needs authenticated user intent and must avoid classifying benign checksum collisions, intentional restores, and cross-account duplicates incorrectly.

## Before writing software — upstream-first research

Community interest predates this project. Relevant upstream discussions include:

- [Discussion #4282 — Avoid resyncing if deleted manually](https://github.com/immich-app/immich/discussions/4282) (request history from 2023).
- [Discussion #5935 — Optionally prevent photos reuploads after deletion](https://github.com/immich-app/immich/discussions/5935).
- [Discussion #22507 — Do not automatically re-upload photos deleted via Web UI](https://github.com/immich-app/immich/discussions/22507).
- [Issue #23897 — Mobile backup re-uploads deleted duplicates](https://github.com/immich-app/immich/issues/23897).
- [PR #29922 — remote trash/restore synchronization](https://github.com/immich-app/immich/pull/29922).
- [PR #30275 — remote deletion review mode](https://github.com/immich-app/immich/pull/30275).

The December 22 Build research handoff reported the last two PRs **open at its checkpoint**. Their merge status, API effects and whether they meet the precise *keep the iPhone original, exclude only Immich* requirement must be rechecked **before implementation**. Nearby upstream features may synchronize deletion to the device, which is **not** acceptable for this project's preservation requirement.

### Decision gates

1. Recheck upstream proposals, merged changes, mobile/server versions and available officially supported extension points.
2. Determine whether built-in behavior already safely meets all requirements. **Stop independent development if a satisfactory solution exists.**
3. Consider contributing a fix to Immich first if upstream integration is safer and welcomed.
4. If an independent tool is justified, create a test-only feasibility spike, with no production upload changes or database schema edits.
5. Test prevention of repeat uploads **without** false-success backup reporting or infinite retries, and verify legitimate uploads, account isolation, manual allowlisting, restarts and rollback.
6. Only after architecture and test results, decide whether a **separate public repository** and community release are appropriate.

## Proposed open-source publication

A **separate repository** named `Thait97/immich-reupload-guard` is proposed but **not created**. A future implementation would need source and automated tests, installation/Compose examples, supported versions, changelog, security and contribution policy, documentation and explicitly reviewed licensing.

**Proposed copyright notice for original eligible work:** © 2027 Thai Gia Tran. **License not selected.** AGPL-3.0 has been proposed, particularly for a derivative of Immich source; for wholly independent work, AGPL-3.0 or MIT can be assessed after architecture selection. All applicable original copyright and third-party licenses must be preserved; the project must be clearly labeled **unofficial**.

## Safety, release and portfolio boundaries

- Preserve photos on the phone; never automatically delete local originals.
- No real-world uploads may be blocked or reported as safely backed up until independently verified behavior is established.
- No direct production database schema modifications, destructive operations, unreviewed proxies or new services are authorized.
- Keep all existing album automations, backups and rollback mechanisms unchanged.
- Do not publish user data, checksums, asset IDs, private paths, credentials or screenshots with sensitive information.
- **Status remains Planned.** Progress on research is **not** a completed software implementation.

**Portfolio narrative:** Controlled reproduction → content-vs-asset identity insight → upstream research → API and safety feasibility → tested design → potential open-source contribution. This shows software engineering discipline **without claiming the unbuilt tool exists**.

[Master project status](PROJECT-STATUS.md#77-immich-re-upload-guard) · [Album automation publication assessment](../automation/album-automations-publication-readiness.md) · [Open Source R&D](OPEN-SOURCE-RESEARCH-DEVELOPMENT.md).

# Automated Encrypted Configuration Backups — Project #62

**Status: Deployed — Pending Verification**, as recorded in the December 19, 2026 Roadmap handoff. **Do not mark complete** until actual scheduled and production-archive restore evidence satisfies all open acceptance gates.  
**Purpose:** Securely preserve recoverable system, automation and Docker deployment configuration using encrypted, integrity-checked archives without publishing sensitive configuration contents.

## December 29 operational follow-up — not closure evidence

The Build handoff reported a **successful manual configuration backup service run** ending **20:05:19 PST** with exit status **0**. This is evidence of operational execution; it does **not** independently establish that the final production archive was restored on a separate MacBook, that all destination archives and v4 configuration manifests were compared, or that failure-reporting/storage-boundary completion gates were fully closed.

**Official status remains Pending Verification** unless the Roadmap later supplies completion evidence. [December 29 maintenance](../maintenance/ubuntu-docker-maintenance-2026-12-29.md).

## Why this project matters

A homelab can contain irreplaceable service configurations, monitoring rules and deployment metadata. Recovering data files alone does not necessarily recreate applications or system settings. Configuration archives provide a separate restoration layer complementary to existing Immich media backups, PostgreSQL backups and future full-host recovery exercises.

**These are not full backups of applications, database content, Docker volumes or personal media.**

## Deployed design — evidence from the Build handoff

```text
Configured source registry (55 sources + three explicit paths)
          + Docker deployment metadata (nine containers)
                              |
                      Collection / manifest
                              |
                  GPG public-key encryption
                              |
                  Encrypted configuration set
                              |
                      SHA-256 verification
                    /                 \
           Primary SSD archive    Secondary HDD copy
                    \                 /
               Controlled retention and size limits

Recovery is separate:
Encrypted archive + independently protected private key
            -> isolated decryption and restore validation
```

### Encryption and recovery-key separation

- **GPG public-key encryption** uses an **RSA-3072 primary key and an encryption subkey**.
- The **production backup keyring contains no private key**.
- An **AES-256 encrypted private-key recovery vault** is retained on the MacBook.
- An additional recovery-vault copy is held on an **existing WD My Passport drive**.
- **Isolated private-key recovery succeeded** in testing.
- Recovery-vault contents, fingerprints, key material and secrets are intentionally excluded from this public document.
- The next key renewal must be planned **before December 19, 2028**.

The supplied handoff establishes GPG encryption and AES-256 protection of the Mac recovery vault, but does **not** identify every exact archive cipher option or supply a public crypto-policy audit. Do not infer additional guarantees.

### Scope and constraints

- **55 registered configuration sources**, plus **three explicit included paths**.
- Sanitized, encrypted Docker deployment metadata covers **nine containers**.
- Archives are stored on primary SSD and copied to the secondary HDD.
- **SHA-256 integrity verification** supports detection of altered backup content.
- Destination **drive UUID validation** rejects an unexpected storage target.
- Duplicate scheduling and concurrent/overlapping executions are guarded.
- Incomplete backup sets are cleaned up.
- **90-day retention is configured**; real retention aging of 90 days has **not** occurred.
- Maximum individual backup set size: **16 MiB**.
- Maximum storage budget: **512 MiB per backup location**.
- Daily systemd timer configured for **8 PM Pacific**.

The exact unit source, encryption script and configuration manifest were not supplied for public source-code review. This case study does not reproduce or invent them.

## Tests already verified

| Test | Verified observation |
| --- | --- |
| Prototype restore of original configuration sources | **51/51** |
| Missing prototype sources | **0** |
| Selected file integrity | **4/4 PASS** |
| Docker metadata recovery | **9/9 containers** |
| Private keys in production keyring | **0** |
| Secondary HDD archive replication | **PASS** |
| Wrong-destination drive rejection | **PASS** |
| Duplicate execution prevention | **PASS** |
| Overlapping execution rejection | **PASS** |
| Simulated expiration cleanup | **PASS** |
| Manual production systemd execution | **PASS** |
| Isolated private-key recovery | **PASS** |

**The 51/51 prototype result is not a claim that the final 55-plus-three-source production manifest has already been recovered successfully.** Those are different checkpoints. Simulated expiration is likewise distinct from an actual 90-day-old production archive expiring.

## Remaining completion gates (open as of the 7:21 PM PST handoff)

1. Observe the **genuine December 19 8:00 PM Pacific scheduled run** and its exit/reporting status.
2. Confirm the **primary SSD and secondary HDD encrypted archives match** at the verified checkpoint.
3. Decrypt/recover the **final production archive on the MacBook in isolation**.
4. Confirm the **final source manifest** and all nine Docker container metadata records.
5. Verify that **Immich v4 configuration** is captured after the application migration.
6. Reconcile **failure reporting and storage-limit boundary behavior** with the defined acceptance gates.

No completion date has been assigned. Further verification may be reported after this handoff; the documentation must be updated only from the subsequent verified evidence.

## Risk, recovery and operational boundaries

The private key is required to decrypt backup archives. A missing or unrecoverable private key can render encrypted backups unusable, so independent recovery material and tested recovery are essential. Secure storage separation also means that a copy of the key vault does not prove the whole host is recoverable.

Physical storage remains limited to the existing environment; redundant copies do not eliminate site-wide risks. The backup HDD has an existing SMART caution. Backup completion and checksum success do not independently prove that every application can be rebuilt.

This workstream demonstrates **least-exposure key management, encryption, repeatable backups, data-integrity testing, failure-path safety and isolated recovery**, but it remains **Pending Verification**.

## Related work

[Master #62](../docs/PROJECT-STATUS.md#62-automated-configuration-backups) · [Software roadmap](../docs/SOFTWARE-ROADMAP.md) · [Backup architecture](../docs/backup-architecture-2026-12-13.md) · [Immich v4 change report](../maintenance/immich-v4-upgrade-2026-12-19.md).

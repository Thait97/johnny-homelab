# Docker Registry Failure-Path Testing — December 8, 2026

**Project #57 — Completed**. All **10/10 isolated software-level tests** passed. This was not a production network outage test.

## Purpose
The Python Docker application update checker needs to distinguish unavailable registry data from a genuine up-to-date or outdated image. A failed check must report **UNKNOWN** instead of inventing a conclusive result.

## Test coverage and results
- Successful baseline and ordinary registry response.
- Timeout and connection-error responses.
- Registry unavailability and HTTP **503**.
- UNKNOWN classification for unavailable/indeterminate image comparisons.
- Propagation of UNKNOWN into aggregate reporting.
- Continued checking of unaffected applications where possible.
- Recovery of normal checker behavior after removing simulated failures.

**Result:** 10 of 10 isolated tests passed. The original update-checker source remained unchanged and production containers remained running. The handoff did not contain a comprehensive *before-and-after Docker image inventory*, so do not claim image inventory equivalence was proven.

## Safety and limitations
The failure cases were simulated in software, not by disconnecting the production server, altering its firewall, or modifying live Docker networking. A clean isolated suite does not establish that all real-world registry outages and authentication problems are covered. Existing protections remain: image checks are read-only, PostgreSQL/Valkey are excluded, and updates are not automatically deployed.

[Docker checker design](../automation/docker-application-update-checker.md) · [Digest comparison incident](docker-containerd-image-digest-comparison.md)

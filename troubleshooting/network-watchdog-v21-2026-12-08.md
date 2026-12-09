# Network Watchdog V2.1 — Environment-Specific systemd Failure and Recovery

**Project #13 — Completed**. V2.1 corrective deployment December 8, with overnight scheduled verification December 9.

## Problem
The original V1 network watchdog was written around a hardcoded **Wi-Fi interface**. The server had since moved to **wired Ethernet**, making the old network-path assumption unreliable.

## V2 implementation
V2 detects the active interface, then checks Ethernet link, gateway, two internet reachability targets, DNS resolution and Tailscale backend status. It persists network health state and logs **transitions** between failed and recovered conditions, using atomic state-file replacement to avoid partially written state.

**Isolated validation:** 17/17 tests passed for the V2 implementation.

## First genuine scheduled incident
The first two actual scheduled V2 runs failed even though the production network was operational. The systemd execution environment did not provide the `HOME` variable; strict Bash variable checking treated the missing variable as an error. Interactive shell assumptions therefore did not hold for the systemd service.

| December 8 PST | Scheduled result |
| --- | --- |
| 21:59:38 | V2 failed |
| 22:04:40 | V2 failed |
| 22:09:48 | V2.1 **HEALTHY — INITIAL** |
| 22:14:58 | V2.1 **HEALTHY — UNCHANGED** |

## V2.1 repair and safety
The correction removed reliance on `HOME`, established a dedicated persistent state directory, and retained the **five-minute timer**. Targeted tests explicitly ran with `HOME` unset. V1 and V2 rollback copies were preserved. Genuine V2.1 scheduled runs passed and operation continued overnight on December 9.

**Important test boundary:** The entire **17-case mocked suite** was run against V2. V2.1 passed targeted regression tests and scheduled production checks, but a complete independent 17-case V2.1 rerun was **not** documented.

No automatic network restart, interface reset, SSH change, firewall change or Tailscale remediation was enabled. Monitoring remains observational to avoid accidentally severing remote administrative access.

## Technical lessons
- Never assume a systemd service inherits an interactive shell's environment.
- Pair isolated failure simulation with **real scheduled execution evidence**.
- Persistent state enables transition-oriented monitoring and avoids repeated noise.
- Preserve failed deployment evidence and rollback versions when repairing a defect.

[Network Watchdog project documentation](../automation/network-watchdog.md)

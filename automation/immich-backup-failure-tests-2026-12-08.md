# Immich Backup Failure-Path Hardening — December 8, 2026

**Project #9: Completed against isolated test acceptance scope.** **17/17 tests passed.**

The scheduled weekly full-photo backup uses rsync, mount and disk checks, shared locking, production service stop/start coordination, and a persistent successful-completion marker.

## Tests
| Suite | Passed |
| --- | ---: |
| Backup prerequisites | 6/6 |
| Failure and recovery | 5/5 |
| Completion-marker behavior | 6/6 |
| **Total** | **17/17** |

The isolated tests covered concurrent execution prevention, source/destination mount presence, destination **drive UUID** validation, minimum free space, rsync failure propagation, container-restart recovery, post-backup health checks and completion-marker integrity.

No production drive was unmounted, no real photos or backups were deleted or altered, and the production script and completion marker were preserved.

## Important limitation
The live weekly backup script does **not independently validate the source photo drive UUID**. It validates source mount presence and the destination drive UUID; adding a source-drive identity check would be a separate future production change requiring authorization.

The tests used isolated fixtures and fault simulations, not live production-drive disconnection or destructive failure testing.

[Weekly backup and retention](immich-backup.md) · [Isolated recovery procedure](../docs/immich-recovery-runbook.md)

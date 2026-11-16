---
name: Run a short declared list of repo-wide checks before delivery
aliases: [precheck list]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Declare a short list of repo-wide quick checks (at most 32, 120 s in total, argv only) and run them on the exact candidate before delivery, whatever the change touched.

## Sources
- notes/items/gh-dagoste-squadra.md: Squadra's precheck config and runner

## History
- 2026-11-16 b8: created from Squadra

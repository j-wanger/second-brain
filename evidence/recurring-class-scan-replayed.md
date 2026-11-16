---
name: A small scan for a recurring failure class caught every past case
aliases: [replay a check on past fix parents]
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A 23-line diff scan for a recurring launch-defect class, replayed on the parent of each of three past fixes, caught 3 of 3; on the current tree it flagged 9 lines in 491 files, none a live bug.

## Sources
- notes/items/nodejs-org-api-child-process-html-spawning-bat-and-cmd-files-on-windows.md: three replayed cases; misses commands built at runtime; a file-level version flagged 95 files, nearly all noise, so it fits only as a printout at a stop step, not as a gate

## History
- 2026-11-16 b10: created from the Node batch-file spawning docs

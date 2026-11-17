---
name: "A failed session raised the chance the next one failed"
kind: finding
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: evidence+}
---
After a session with a visible agent failure, the next session failed with probability 0.519 against 0.336 otherwise; operational errors, such as a shell operator the platform's shell rejects, had the highest repeat lift, 4.10.

## Sources
- notes/items/arxiv-org-abs-2605-29442.md: next-session misalignment 0.519 against 0.336; observational
- notes/items/arxiv-org-abs-2605-29442.md: operational errors such as && in PowerShell had repeat lift 4.10; the note infers they belong in a shim, not a memory line
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: repo poster; next-session misalignment 0.519 against 0.336, +54%; observational

## History
- 2026-11-16 b42: created from the coding-agent misalignment study
- 2026-11-16 b42: repeat-lift observation added from the same source
- 2026-11-17 b99: Sources line from the misalignment replication repo

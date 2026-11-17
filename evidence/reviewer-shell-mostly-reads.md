---
name: Reviewer shell use was mostly reads and re-deriving the diff
kind: finding
attached_to:
  - {to: consolidate-tools-by-task, as: evidence+}
---
Of 1016 reviewer shell calls, 64% were searches, file reads and listings, and 82% of git use re-derived the change set the prompt already carried; two narrow git tools covered the rest in place of a shell.

## Sources
- sources/repos/VirtusLab__orca.md: run-cost study 12; reviewer transcripts plus 16 live probe runs, one model

## History
- 2026-11-17 b108: created from the Orca repo

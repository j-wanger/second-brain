---
name: A simulated user was given the files to modify
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
In one clarification benchmark, the simulated user was given the list of files to modify along with the full issue, leaking where the fix goes into its answers.

## Sources
- notes/items/arxiv-org-abs-2502-13069.md: read in the code by the note

## History
- 2026-11-16 b49: created from Ambig-SWE

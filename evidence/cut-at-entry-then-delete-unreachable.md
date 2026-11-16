---
name: "Remove a feature at its entry, then delete what became unreachable"
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
To remove a feature, cut its entry first (the flag's parse branch, the command registration), then delete only the code that became unreachable, rather than deleting lines that tests do not need.

## Sources
- notes/items/arxiv-org-abs-2604-17717.md: the manual ground-truth method: cut unkept flag branches, fold constants, dead-code elimination; high annotator agreement

## History
- 2026-11-16 b33: created from the code-debloating ground-truth study

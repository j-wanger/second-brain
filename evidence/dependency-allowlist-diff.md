---
name: Flag any new dependency name against an allowlist after each run
kind: technique
attached_to:
  - {to: flag-unrequested-changes, as: technique}
---
After each run, diff dependency files, lockfiles and install commands in the transcript against the allowed dependency list, and flag any new package name, deterministically, with no model.

## Sources
- notes/items/arxiv-org-abs-2605-09594.md: the note's proposal from the paper's ablation; untested; would also catch honest hallucinated packages

## History
- 2026-11-16 b67: created from Trust Me, Import This

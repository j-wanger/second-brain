---
name: Cap total rule words across loaded and on-demand files
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A lint check caps the total words of rule text across always-loaded and on-demand files, so a lesson must be retired before another is added and a cap on one file cannot just move text elsewhere.

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: check 17 in the released template's lint script

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures

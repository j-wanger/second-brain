---
name: Count added and deleted lines apart in size rules
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Keep added and deleted lines as separate measures; a rule on total change flags deletion-heavy cleanup changes, often the ones wanted most.

## Sources
- notes/items/arxiv-org-abs-2601-00753.md: the note's rule; the paper finds added lines carry most of the signal

## History
- 2026-11-16 b41: created from the agent PR review-effort paper

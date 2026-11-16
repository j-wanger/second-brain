---
name: Each planted bug carries a witness test
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Dedupe generated planted bugs by normalised text, then require each to carry a witness test that passes on both correct implementations and fails on the bug, proving it is not equivalent without human labelling.

## Sources
- notes/items/arxiv-org-abs-2406-09843.md: proposed by the note (unmeasured) in place of the paper's manual check, where two authors hand-checked 577 surviving mutants at about 13 hours each

## History
- 2026-11-16 b16: created from the LLM-versus-rule mutation study

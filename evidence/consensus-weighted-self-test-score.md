---
name: Score sampled solutions by tests passed times test consensus
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
Pool the model's generated test lines; score each sampled solution by lines passed times the most solutions passing any one of those lines, and accept the top one only if its score clears a set fraction of the maximum.

## Sources
- notes/items/arxiv-org-abs-2405-15842.md: CodeT-derived score with gate theta x k_i x N_t; the best theta was usually 0.9 or 1.0

## History
- 2026-11-17 b72: created from the code-model cascade paper

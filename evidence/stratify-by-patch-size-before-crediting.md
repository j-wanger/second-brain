---
name: Stratify scores by patch size before crediting a variant
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Compare variants within patch-size strata before crediting one, so a variant that only shrinks or grows its output does not win on size alone.

## Sources
- notes/items/arxiv-org-abs-2601-00753.md: Table 4 stratifies by size quartile; the use for crediting variants is the note's

## History
- 2026-11-16 b41: created from the agent PR review-effort paper

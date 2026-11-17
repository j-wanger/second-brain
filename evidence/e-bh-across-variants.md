---
name: Control false discoveries across variants with e-BH
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
---
When several variants are tested, reject the k largest e-values where the k-th largest is at least K/(k alpha). This controls the false discovery rate under arbitrary dependence, including data collected adaptively and stopped at any time.

## Sources
- notes/items/arxiv-org-abs-2210-01948.md: Section 6.2; the note infers it is useful only when several variants can be promoted per round

## History
- 2026-11-17 b76: created from the game-theoretic statistics survey

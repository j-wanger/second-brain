---
name: A perfect mutation kill score still left behaviours untested
kind: finding
attached_to:
  - {to: behaviour-coverage-against-intent, as: evidence+}
---
Mutation kill score predicted untested behaviours better than line coverage (Spearman 0.377, R² 0.162), yet 29.6% of methods with a perfect kill score still had an untested behaviour.

## Sources
- notes/items/arxiv-org-abs-2606-10417.md: ten Defects4J libraries

## History
- 2026-11-16 b56: created from Beyond Coverage and Kill Scores

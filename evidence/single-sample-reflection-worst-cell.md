---
name: Single-sample reflection had the worst nightly cell; diverse rollouts cut it
kind: finding
attached_to:
  - {to: localize-the-edit-site, as: evidence+}
---
Across 18 cells, reflection from one cached sample gave mean change −2.66 and worst cell −52.8; K=5 diverse rollouts gave +0.24 and −4.0, adding recall +0.53 and −2.4. One seed per cell.

## Sources
- sources/repos/microsoft__SkillOpt.md: docs/sleep/RESULTS.md; reflection relies on contrast between independent rollouts; the authors treat gaps under about 1.5 points as noise
- sources/repos/microsoft__SkillOpt.md: the worst cell alone: with diverse rollouts the same gate-free cell went 0.554 to 0.586 (+2.7) instead of 0.554 to 0.026; one cell, single seed

## History
- 2026-11-18 b141: created from the SkillOpt repo study
- 2026-11-23 b177: Sources line from the SkillOpt note's measurement items (the worst cell fixed); statement unchanged

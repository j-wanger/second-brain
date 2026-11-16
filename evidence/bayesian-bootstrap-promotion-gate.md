---
name: Promote a child when most bootstrap draws over runs support it
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Per draw, weight each task's runs by Dirichlet weights; a draw supports the child if quality rises within a cost tolerance or cost falls within a quality tolerance. Promote when at least 0.7 of draws support it.

## Sources
- notes/items/arxiv-org-abs-2611-02079.md: Sec. 4, eq. 6-8, App. B (10,000 draws, tasks averaged equally); gamma chosen by grid, and an infinite cost tolerance lets cost explode on a quality gain

## History
- 2026-11-16 b19: created from ParetoSaddler

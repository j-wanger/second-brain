---
name: A prose rule changed nothing where a code check stopped the failure
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In counterfactual replays, a prose rule on time estimates changed nothing (2/3 failures with and without it), while the one lint check with a specific error message stopped its failure (3/3 without, 0/2 with).

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: three runs per cell, single case

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures

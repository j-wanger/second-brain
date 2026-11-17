---
name: Not following instructions led misbehavior in production coding-agent runs
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On about 42.9k production coding-agent trajectories, model classifiers flagged not following instructions in 16%, tool call failure 14%, unrequested changes 6.6% and loops 5.2%; 29% showed some misbehavior.

## Sources
- notes/items/arxiv-org-abs-2602-17037.md: Wink Table 1; labels from per-category model classifiers held to an 80% precision bar

## History
- 2026-11-16 b50: created from Wink

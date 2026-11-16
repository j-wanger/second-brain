---
name: Anchoring generated bugs to real ones raised repair, but only combined
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
Average fix rate: base 25.8, test-only self-play 29.1, reference mixing alone 29.5, similarity shaping alone 30.9, both 36.1. A pool of 50 real bugs already helped, and its makeup steered which bug source improved.

## Sources
- notes/items/arxiv-org-abs-2607-03523.md: Anchored Self-Play Table 1a, Sec. 7.3; the paper says 20% reference sampling while the launcher sets 0.5

## History
- 2026-11-16 b26: created from Anchored Self-Play

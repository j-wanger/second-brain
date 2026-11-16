---
name: "A cheap failure monitor's simulator score collapsed on real corpora"
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
An echo-state step monitor trained on healthy runs detected 71% of failures in simulation at a 5% false-alarm budget, but 4.8% on an external corpus and 31% on another; 3 of 15 real healthy runs false-alarmed.

## Sources
- notes/items/arxiv-org-abs-2608-02464.md: Real-Time Detection and Repair of LLM Agent Failures, section 11 and CLAIMS.md; needs a healthy baseline per model and serving setup
- notes/items/arxiv-org-abs-2608-02464.md: without recalibration, cross-family AUROC fell to 0.527

## History
- 2026-11-16 b33: created from Real-Time Detection and Repair of LLM Agent Failures
- 2026-11-16 b33: cross-family AUROC logged as a second item

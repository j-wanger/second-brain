---
name: Constraint evidence raised failure localization on one of three benchmarks
kind: finding
attached_to:
  - {to: label-first-unrecoverable-step, as: evidence+}
---
With a model judge over 3 runs, adding constraint-violation evidence raised critical-step accuracy from 29.9% to 42.7% and category accuracy from 30.8% to 47% on one benchmark, but only 80.2% to 82.5% on short traces; another stayed near 33-36%.

## Sources
- notes/items/arxiv-org-abs-2602-02475.md: AgentRx Tables 3-4, gpt-5 judge; the 75% headline is against a modified prompt from another paper, not the authors' own judge-only baseline

## History
- 2026-11-16 b29: created from AgentRx
- 2026-11-16 f-b29: name corrected to 'on one of three benchmarks' (verifier b29, log 3797): the note gives no trace lengths for Magentic-One, where nothing improved; only tau-bench clearly gained

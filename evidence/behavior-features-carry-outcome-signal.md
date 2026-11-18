---
name: Behaviour features carried most of the outcome signal
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
In an outcome predictor over trajectory prefixes, behavioural features (activity counts, steps since last edit or test, repeated actions, failure-count trend) carried most of the signal; gold-patch reference features added little, and the success head was weak without them.

## Sources
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval ablation, Section V-C; reference-free benchmarks ranked with the failure head alone
- sources/repos/inphotoo__earlyeval.md: README ablation: coverage 34.8% with all features, 23.4% without behavioural ones, 32.1% without reference ones

## History
- 2026-11-17 b77: created from EarlyEval
- 2026-11-17 b132: Sources line added from the EarlyEval repository note

---
name: Weight each trajectory prefix by inverse run length
kind: technique
attached_to:
  - {to: early-stop-pays-above-break-even, as: technique}
---
When every prefix of a run becomes a training row labelled with the final outcome, weight each prefix 1/(T+1), so long runs do not dominate the training set.

## Sources
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval, Section III-C; runs under 10 steps are dropped
- sources/repos/inphotoo__earlyeval.md: sample_weight 1/denom in the robustness script; features include repeated identical actions and submitting without a test

## History
- 2026-11-17 b77: created from EarlyEval
- 2026-11-17 b132: Sources line added from the EarlyEval repository note

---
name: Training on tasks filtered for clear issues and adequate tests raised resolve rate
kind: finding
attached_to:
  - {to: unverified-trajectories-still-teach, as: evidence-}
---
An SFT model trained on SWE-rebench data filtered by a clarity and test-adequacy labeller reached 66.2% on SWE-bench Verified, against 57.8% for the best baseline filter.

## Sources
- notes/items/arxiv-org-abs-2610-39417.md: ExLabel Table 5
- conflicts with: verification-threshold-no-sft-difference

## History
- 2026-11-17 b75: created from ExLabel
- 2026-11-17 f-b75: moved from measure-checker-on-a-panel (evidence+) to unverified-trajectories-still-teach (evidence-) (verifier b75, log 11583): a downstream SFT gain from filtering tasks bears on how much checking fine-tuning data needs; conflicts line added

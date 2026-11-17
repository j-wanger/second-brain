---
name: Training on a blind verifier's rejections made the model worse
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence-}
---
Fine-tuning small models on an outside verifier's rejections made them worse, up to collapse, with every teacher tried. An outside check is not enough when it accepts many wrong answers.

## Sources
- notes/items/arxiv-org-abs-2609-01345.md: section 5; single seed, math tasks
- sources/repos/AltSlate-Labs__cascade-blindspot.md: RESULTS_REAL.md: 1.5B student; gpt-4o and a same-family 32B teacher both drove error to 1.00 by format collapse; single-seed LoRA runs with unbounded seed variance

## History
- 2026-11-16 b13: created from the cheap-verifier cascade paper
- 2026-11-17 b87: refined with the cascade-blindspot repo note; statement unchanged

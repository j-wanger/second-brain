---
name: Training on a blind verifier's rejections made the model worse
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence-}
---
Fine-tuning small models on an outside verifier's rejections made them worse, up to collapse, with every teacher tried. An outside check is not enough when it accepts many wrong answers.

## Sources
- notes/items/arxiv-org-abs-2609-01345.md: section 5; single seed, math tasks

## History
- 2026-11-16 b13: created from the cheap-verifier cascade paper

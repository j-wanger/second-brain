---
name: Mix real reference bugs into the fixer's training
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
When one policy trains as both bug generator and fixer, give the fixer a real reference bug instead of the generated one with a fixed probability, such as 0.5, so it keeps seeing the target distribution.

## Sources
- sources/repos/cchoi1__anchored_self_play.md: train_generator_fixer_flow.sh PREGEN_BUG_TRAIN_PROB; the paper text says 20%

## History
- 2026-11-17 b117: created from the anchored_self_play repo study

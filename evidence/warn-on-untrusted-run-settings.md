---
name: Warn on run settings that undermine a self-improvement result
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before a self-improvement run, print a warning for each setting that undermines trust in its result: the learner runs unsandboxed and can read the test split, inherits environment keys, reaches the network, or gets validation data that may hold answers.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: hermit/trainer/trainer.py warns and never blocks

## History
- 2026-11-17 b96: created from the Hermit repo's trainer

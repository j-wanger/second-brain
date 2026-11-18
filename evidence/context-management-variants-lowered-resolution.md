---
name: Three context-management arms each lowered resolution
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
With one 30B local model on the same 10 instances, every context-management arm resolved fewer than none (30%): aggressive pruning with new prompts 10%, observation masking with trimmed prompts 20%, with the original prompts 10%.

## Sources
- sources/repos/pepealonso95__TDAD.md: EXPERIMENTS.md; single runs; prompts also changed in two variants; one instance called highly stochastic; the authors say masking made the model lose what it had tried

## History
- 2026-11-18 b148: created from the TDAD repo study
- 2026-11-18 f-b148: verifier b148 (log 19862): restated by arm; the source's third arm is masking with the original prompts, and no loop-detection arm is reported

---
name: Three context-management variants each lowered resolution
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
With one 30B local model on the same 10 instances, pruning old turns to summaries, observation masking and loop detection all resolved fewer than no context management: 10%, 20% and 10% against 30%.

## Sources
- sources/repos/pepealonso95__TDAD.md: EXPERIMENTS.md; single runs; prompts also changed in two variants; one instance called highly stochastic; the authors say masking made the model lose what it had tried

## History
- 2026-11-18 b148: created from the TDAD repo study

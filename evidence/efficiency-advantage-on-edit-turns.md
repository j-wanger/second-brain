---
name: Credit compute savings only to the context-edit turns
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
  - {to: cost-penalty-within-reward-tier, as: technique}
---
In RL for self-managed context, give every token the task reward; on context-edit turns of successful runs, add an efficiency term, a clipped relative FLOPs saving against the group's successful siblings, weight 0.25. Unsuccessful runs get no efficiency term.

## Sources
- sources/repos/facebookresearch__context-language-models.md: clm_rl/README.md and the slime_bridge dual-channel advantage patch
- conflicts with: cost-breaks-ties-only

## History
- 2026-11-17 b125: created from the Context Language Models repo study
- 2026-11-17 f-b125: statement keeps the successful-only condition, and conflict with cost-breaks-ties-only recorded (verifier b125, log 17332): that technique says cost is never a second reward term in RL
- 2026-11-22 b176: also attached to cost-penalty-within-reward-tier as technique (second-source pass: an independent second source for that idea; both verifiers accepted)

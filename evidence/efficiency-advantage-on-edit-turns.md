---
name: Credit compute savings only to the context-edit turns
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
In RL for self-managed context, give every token the task reward and add an efficiency term, a clipped relative FLOPs saving against sibling rollouts with weight 0.25, only on the tokens of context-edit turns.

## Sources
- sources/repos/facebookresearch__context-language-models.md: clm_rl/README.md and the slime_bridge dual-channel advantage patch

## History
- 2026-11-17 b125: created from the Context Language Models repo study

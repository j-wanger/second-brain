---
name: RL with an edit-turn efficiency term raised accuracy with fewer FLOPs
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
Online RL with a dual-channel advantage improved one 9B model on a deep-research benchmark by 47.6% while using 12% fewer FLOPs.

## Sources
- sources/repos/facebookresearch__context-language-models.md: README, Qwen3.5-9B on BrowseComp-Plus; one base model, one epoch on 3,040 prompts; seeds not stated

## History
- 2026-11-17 b125: created from the Context Language Models repo study

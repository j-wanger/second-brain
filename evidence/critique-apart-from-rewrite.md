---
name: The critic criticizes; a separate call rewrites
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
Split critique from rewrite: a critic call criticizes one tagged span given the downstream feedback and is told not to propose a new version; a separate optimizer call writes the rewrite from that critique.

## Sources
- notes/items/gh-zou-group-textgrad.md: TextGrad llm_backward_prompts.py, "DO NOT propose a new version" (unmeasured)

## History
- 2026-11-17 b73: created from the TextGrad repo study

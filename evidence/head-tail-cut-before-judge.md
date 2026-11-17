---
name: Cut long tool outputs and replies to head and tail before judging
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before a model judge reads a trajectory, cut each tool output over 5000 characters and assistant text over 50000 to its head and tail halves, joined by a truncation marker.

## Sources
- sources/repos/MiniMax-AI__mini-vela.md: judge input preparation (unmeasured)

## History
- 2026-11-17 f-b99: created (verifier b99, log 14380): moved from an Implementations line on keep-loaded-context-small; a cut rule with its own thresholds is a technique, beside trim-trajectory-for-judge

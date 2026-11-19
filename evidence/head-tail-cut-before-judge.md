---
name: Cut long tool outputs and replies to head and tail before judging
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Before a model judge reads a trajectory, cut each tool output over 5000 characters and assistant text over 50000 to its head and tail halves, joined by a truncation marker.

## Sources
- sources/repos/MiniMax-AI__mini-vela.md: judge input preparation (unmeasured)

## History
- 2026-11-17 f-b99: created (verifier b99, log 14380): moved from an Implementations line on keep-loaded-context-small; a cut rule with its own thresholds is a technique, beside trim-trajectory-for-judge
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): per-field cut of one judge call's input
- 2026-11-19 f-b169: verifier b169 (log 22638): moved from assemble-one-shot-prompt-by-part to reduce-bulky-input-before-the-model-reads-it (technique): a head-and-tail cut of bulky tool output before a model reads it, not a decision between prompt parts

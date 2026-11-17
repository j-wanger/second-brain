---
name: Estimate agent cost with each turn paying the whole prior conversation
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Estimate a trajectory's token cost triangularly: each assistant turn pays the whole conversation before it as input plus its own message as output, with tool outputs capped at 10,000 tokens, beside the flat sum of message tokens.

## Sources
- sources/repos/SAILResearch__swe-agent-subset-selection.md: tokens counted as characters / 4; an estimate, not provider billing

## History
- 2026-11-17 b103: created from the subset-selection replication package

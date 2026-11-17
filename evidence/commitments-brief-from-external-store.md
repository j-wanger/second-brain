---
name: Brief the agent each turn from an external store of commitments and signatures
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
After each turn, store only commitments grounded in user requests, one file per record, and rebuild files and signatures from git diffs; before each turn, brief the agent on what to preserve, or restart fresh with the brief.

## Sources
- notes/items/arxiv-org-abs-2603-17104.md: ProjectGuard semantic and structural stores with a forecaster LLM writing the brief; no ablation

## History
- 2026-11-16 b51: created from SLUMP (ProjectGuard)

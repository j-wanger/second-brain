---
name: An offline reproduction refuses to start with a model key set
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
An offline reproduction script refuses to run when a model API key variable is set in the environment, so it cannot silently call a model.

## Sources
- notes/items/arxiv-org-abs-2610-16067.md: artifact/scripts/reproduce.sh

## History
- 2026-11-16 b18: created from When Agent Evaluation Becomes Unreliable

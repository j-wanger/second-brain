---
name: Carry only the workspace between checkpoints
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
In an iterative benchmark, run each checkpoint in a fresh container and carry forward only the workspace, not the prior conversation, with the tests hidden, so the agent must read its own code.

## Sources
- notes/items/arxiv-org-abs-2603-24755.md: SlopCodeBench section 2.2, fresh Docker container per checkpoint

## History
- 2026-11-16 b51: created from the SlopCodeBench paper

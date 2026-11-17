---
name: Roll a prompt optimizer back to its best snapshot when the score falls
kind: technique
attached_to:
  - {to: build-on-the-surviving-parent, as: technique}
---
During prompt optimization, evaluate every n steps; if the mean score falls below the best snapshot so far, restore that snapshot before continuing, so later edits build on the best version, not the latest.

## Sources
- sources/repos/ANative-Lab__EvoAgentX.md: textgrad_optimizer.py snapshot and rollback

## History
- 2026-11-17 b86: created from the EvoAgentX repo note

---
name: Tools in three phases let the runtime undo and replay misordered writes
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
  - {to: snapshot-before-destructive-action, as: technique}
---
Each tool has prepare (capture what undo needs), exec and reverse (a self-contained restore script), so the framework undoes and replays misordered writes without the model. Irreversible tools, such as send mail or payment, wait until all lower ranks commit.

## Sources
- notes/items/arxiv-org-abs-2606-15376.md: CoAgent Sec. 6.3

## History
- 2026-11-17 b75: created from CoAgent

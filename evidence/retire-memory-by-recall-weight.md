---
name: Weights rise on reads and decay when idle; delete only the never-recalled at the floor
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Raise a memory's weight per new read (+0.5, capped at 3) and decay it after 30 idle days (-0.1); propose deletion only for items never recalled and at the weight floor.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: core/manage.py; the constants have no shown ablation

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory

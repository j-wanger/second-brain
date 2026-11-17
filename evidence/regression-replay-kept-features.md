---
name: Replaying accepted checks stopped earlier features breaking
kind: finding
attached_to:
  - {to: score-final-state, as: evidence+}
---
Across sessions, an agent whose changes had to replay all accepted witnesses completed 94% of 50 feature targets against 74% without; without them, completion dropped at several checkpoints as earlier features broke.

## Sources
- notes/items/arxiv-org-abs-2610-14161.md: one run per condition, one model; no repeats or significance test

## History
- 2026-11-16 b52: created from Gungnir

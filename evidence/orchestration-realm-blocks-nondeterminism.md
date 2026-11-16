---
name: Run orchestration scripts where clock, randomness and eval throw
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run orchestration or scoring scripts in a sandboxed realm where reading the clock, drawing random numbers and eval throw, so the script cannot take a different path on a rerun.

## Sources
- notes/items/gh-tintinweb-pi-subagents.md: workflow scripts run in a node:vm realm on a worker thread with Date.now, Math.random and eval throwing; the note proposes it as a determinism guard for a scoring runner

## History
- 2026-11-16 b15: created from tintinweb/pi-subagents

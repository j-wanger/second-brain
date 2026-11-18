---
name: Arm a destructive context clear only on a known window size
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A proactive context clear for a long-lived orchestrator fires at a share of the window, so it arms only when the window size is set or reported by the harness, never inferred from the model id.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: clear_on_compact.go; the same model id was seen on 200k and 1M sessions, so an inferred window too small would clear at a fraction of the real one; unmeasured

## History
- 2026-11-17 b115: created from the agent-deck repo study

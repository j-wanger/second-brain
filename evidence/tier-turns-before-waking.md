---
name: Tier a worker's new output by code before waking a supervisor
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Classify each worker turn before waking anyone: a completion marker, an error or a question is urgent and wakes the parent; other new text waits for a digest; a repeat is dropped.

## Sources
- notes/items/gh-asheshgoplani-agent-deck.md: internal/session/turn_classify.go
- sources/repos/asheshgoplani__agent-deck.md: a supervisor's heartbeat reply is parsed by tier: NEED or urgent lines reach the user now, info lines go to a digest, status lines stay local; unmeasured

## History
- 2026-11-16 b44: created from agent-deck; code, not a model, decides when to wake
- 2026-11-17 b115: Sources line from the agent-deck repo study; statement unchanged

---
name: Tier a worker's new output by code before waking a supervisor
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Classify each worker turn before waking anyone: a completion marker, an error or a question is urgent and wakes the parent; other new text waits for a digest; a repeat is dropped.

## Sources
- notes/items/gh-asheshgoplani-agent-deck.md: internal/session/turn_classify.go

## History
- 2026-11-16 b44: created from agent-deck; code, not a model, decides when to wake

---
name: Later turns get a short continuation note, not the whole prompt
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Send the full prompt on the first turn only; later turns on the same thread get a short fixed continuation note, and the runner re-checks task state after each turn, up to a turn cap.

## Sources
- notes/items/gh-openai-symphony.md: agent_runner.ex, max_turns 20 in the reference workflow; value unmeasured, the note would test it only if turn-stalling shows

## History
- 2026-11-16 b22: created from Symphony

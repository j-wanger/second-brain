---
name: Learn off the agent's hot path with parallel reflectors and one writer
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
Move reflection to background workers (3 in parallel) and serialize memory updates through 1 writer, since concurrent writers would read stale state and race; agents keep reading an eventually consistent view of the store.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: ace/steps/reflect.py, update.py and ACE_ARCHITECTURE.md; the docs claim faster learning with no setup given (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study

---
name: Mark a tool result that was never logged apart from an empty one
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Normalize traces into one call-and-result event list, exactly one result per call; a result that was never logged gets an explicit not-logged value, kept separate from empty output.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: events.py; six adapters

## History
- 2026-11-16 b44: created from agent-trace-integrity; the record states its own gap instead of looking like a real empty result

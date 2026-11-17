---
name: Hand a successor only the system prompt and its predecessor's summary
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
To test what a self-written summary carries, compact at a fixed step or on the agent's finish after 2 or more tool calls, and give the successor only the system prompt plus the summary, framed as its own note.

## Sources
- sources/repos/Chuw1__handoff-audit.md: the successor never sees the original request, which the repo lists as a limit

## History
- 2026-11-17 b90: created from the handoff-audit repo

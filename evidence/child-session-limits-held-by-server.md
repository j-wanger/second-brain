---
name: The server holds child-session limits and cascading cancel
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
The server, not the agent, enforces child-session limits (spawn depth 2, 5 concurrent, 15 total per parent); cancel reaches active descendants, counts "already finished" as success, and names any descendant it could not stop.

## Sources
- notes/items/gh-open-inspect-background-agents.md: routes/session-child-spawn.ts and routes/session-children.ts; a child gets the repository but none of the parent's conversation; spawning is gated on trigger words in the user's prompt, which the note judges weaker than a flag

## History
- 2026-11-16 b37: created from Open-Inspect background agents

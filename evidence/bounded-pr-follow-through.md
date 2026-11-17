---
name: "Bound a PR follow-through loop by window, quiet polling and stop conditions"
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
An agent's PR follow-through runs one 30-minute wait window per HEAD, polls quietly and prints only on a state change, and lists explicit conditions on which it stops and asks.

## Sources
- notes/items/gh-tiann-hapi.md: HAPI's AGENTS.md; held only by instruction; its cap of 100 auto-fix rounds the note judges far above anything a measured loop justifies

## History
- 2026-11-17 b69: created from HAPI

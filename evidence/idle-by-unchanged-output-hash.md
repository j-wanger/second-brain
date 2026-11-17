---
name: "Call an agent idle when its output hash stops changing"
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Read the agent's output every 500 ms, hash it and compare with the last hash: unchanged output means idle, a deterministic stall signal with no model call.

## Sources
- notes/items/gh-smtg-ai-claude-squad.md: tmux capture-pane hashed with SHA-256 (HasUpdated); the note would take the idea over an event stream, not the screen scrape; passes only once real runs show silent stalls

## History
- 2026-11-16 b69: created from Claude Squad

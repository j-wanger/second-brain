---
name: Give a tool call and its result one compression decision
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When cutting context, give a tool call and its tool result the same compression decision; a call whose result was handled differently makes the provider reject the replay.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: safety.rs

## History
- 2026-11-16 b60: created from the Headroom repo study

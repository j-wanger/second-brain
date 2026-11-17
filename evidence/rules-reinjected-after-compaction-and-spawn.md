---
name: Re-inject the rule block after compaction and into every sub-agent
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Re-inject the full rule block after context compaction, and append it to every sub-agent prompt, because the parent's prompt context does not reach sub-agents.

## Sources
- notes/items/gh-jisuzzzz-haechi.md: hooks/claude/register.ts
- notes/items/gh-obra-superpowers.md: the pi port re-injects the bootstrap skill after a compaction event; no sub-agent step stated

## History
- 2026-11-16 b45: created from the haechi study
- 2026-11-16 b57: Sources line from Superpowers

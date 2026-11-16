---
name: Build the system prompt from named sections and send only changes
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Build the system prompt from named sections and send only the sections that changed, so updates can arrive mid-session while the prompt cache stays warm.

## Sources
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: pi 1.4.0 diffSystemPromptSections; event-timed delivery inferred from the code, not tested

## History
- 2026-11-16 b39: created from the pi post

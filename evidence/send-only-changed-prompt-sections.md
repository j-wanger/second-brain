---
name: Build the system prompt from named sections and send only changes
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Build the system prompt from named sections and send only the sections that changed, so updates can arrive mid-session while the prompt cache stays warm.

## Sources
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: pi 1.4.0 diffSystemPromptSections; event-timed delivery inferred from the code, not tested

## History
- 2026-11-16 b39: created from the pi post
- 2026-11-19 b169: moved from keep-loaded-context-small to stable-prefix-for-cache (consolidation): section diffs keep the prompt prefix and its cache intact

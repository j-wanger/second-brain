---
name: Select memories for consolidation by recorded use
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Pick memories for consolidation by use: drop those unused beyond a max_unused_days window, falling back to creation time for never-used ones, and rank the rest by usage_count, then recency.

## Sources
- sources/repos/openai__codex.md: codex-rs/memories/README.md (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Codex repo study

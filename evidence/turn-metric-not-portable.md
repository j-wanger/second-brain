---
name: A turn-based metric silently dropped one agent's runs
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An effort classifier that split on turn counts dropped all of one agent's tasks, because that agent emits one turn event per session; tool calls were the portable effort measure.

## Sources
- notes/items/arxiv-org-abs-2607-27250.md: section 4.4, Claude Code versus Codex

## History
- 2026-11-16 b30: created from the two-agent context-file ablation

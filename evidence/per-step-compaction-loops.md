---
name: Per-step compaction kept prompts small but made runs loop
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
Rewriting a bounded working memory after every step kept prompts near 3x the first prompt against 14x without, but output tokens grew 2.3-3.5x as runs looped re-checking values already held in memory.

## Sources
- notes/items/arxiv-org-abs-2610-20959.md: Sec. 4.4

## History
- 2026-11-16 b30: created from Same Context, Different Agents

---
name: A rule-based compaction beat full context and an LLM summarizer
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On Terminal-Bench 2.0 with Kimi K2.6, rule-based compaction scored 61.42% at 32K and 16K against 59.16% with full context and 55.45% for the scaffold's LLM summarizer; in Claude Code, 76.69% against 70.97% for native auto-compaction.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: TeX source results; a few points on a small task set, seed counts unconfirmed, so beating noise is unverified
- conflicts with: compaction-strategy-changes-hurt-some-models

## History
- 2026-11-17 b81: created from CliffCompaction

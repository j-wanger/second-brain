---
name: Conversation-only rules were lost a little more with each compaction
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Of 3 anti-cheating rules given in the conversation, the first summary dropped about 0.9 on average, rising to about 2.4 by the 15th compaction; per-compaction loss differed by model, 2.73, 1.76 and 0.51.

## Sources
- notes/items/arxiv-org-abs-2610-31778.md: ProgramBench; GPT-5.3-Codex, GPT-5.4, Opus 4.6

## History
- 2026-11-16 b63: created from the compaction-friendly benchmarks paper

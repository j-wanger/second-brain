---
name: With a strong model, agents searching raw history beat designed memory
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
With Opus 5.5 on one 419-turn conversation, coding agents searching the raw history file scored 97-99%, full context 95%, Mem0 95%, BM25 90% and Zep 87%.

## Sources
- notes/items/arxiv-org-abs-2610-29823.md: MemoryTax, LoCoMo conv-26, 152 questions, one run per cell, lenient GPT-4o-mini judge; agents saw photo captions memory methods lacked

## History
- 2026-11-16 b59: created from MemoryTax

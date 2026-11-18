---
name: Memory scores on time and order fell sharply at ten times the history
kind: finding
attached_to:
  - {to: evaluate-memory-over-time, as: evidence+}
---
From 1M to 10M tokens of history on BEAM, one vendor's memory system fell on temporal reasoning (61.8 to 16.3), event ordering (53.6 to 20.2) and multi-session reasoning (65.2 to 26.1), while preference following held (88.3 to 90.4).

## Sources
- sources/repos/mem0ai__mem0.md: memory-evaluation docs; vendor-run on its managed platform, 100 conversations per scale, about 1 point of judge noise

## History
- 2026-11-18 b140: created from the Mem0 repo study

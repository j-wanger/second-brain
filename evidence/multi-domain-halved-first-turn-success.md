---
name: Multi-domain tasks roughly halved memory systems' first-turn success
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Moving from single-domain to multi-domain preference tasks cut first-turn interactive success for every memory system, such as RAG from 0.461 to 0.204 and MemOS from 0.548 to 0.306.

## Sources
- sources/repos/PolarisLiu1__PERMA.md: README single- and multi-domain tables; the simulated user is itself a model that sees the gold dialogue history

## History
- 2026-11-17 b102: created from the PERMA repo

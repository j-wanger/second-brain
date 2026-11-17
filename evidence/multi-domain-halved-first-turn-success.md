---
name: Multi-domain tasks roughly halved memory systems' first-turn success
status: dropped
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Moving from single-domain to multi-domain preference tasks cut first-turn interactive success for every memory system, such as RAG from 0.461 to 0.204 and MemOS from 0.548 to 0.306.

## Sources
- sources/repos/PolarisLiu1__PERMA.md: README single- and multi-domain tables; the simulated user is itself a model that sees the gold dialogue history

## History
- 2026-11-17 b102: created from the PERMA repo
- 2026-11-17 f-b102: dropped (verifier b102, log 14673): a uniform drop for every system is not a class an average hides, so it does not support no-weighted-composite-score; no stored idea covers it and the source states none

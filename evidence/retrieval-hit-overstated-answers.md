---
name: Retrieval hit rate overstated answer accuracy
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
On a 20-question LongMemEval-S sample, hit@5 was 0.800 but end-to-end answer accuracy was 9/20 (0.450), with one model answering and judging; the authors label it illustrative, not a baseline.

## Sources
- sources/repos/akitaonrails__ai-memory.md: retrieval A/B report, one run

## History
- 2026-11-17 b111: created from the ai-memory repo study

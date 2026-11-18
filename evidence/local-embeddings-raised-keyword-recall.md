---
name: Local embeddings raised recall over keyword search alone
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
On 470 LongMemEval-S questions, adding local embeddings to keyword search raised hit@5 from 0.666 to 0.815 and recall@10 by +0.254, at +89 ms median latency; two independent runs gave 0.815 and 0.821.

## Sources
- sources/repos/akitaonrails__ai-memory.md: retrieval A/B before raw observations were indexed; one host; context tokens estimated as chars/4

## History
- 2026-11-17 b111: created from the ai-memory repo study

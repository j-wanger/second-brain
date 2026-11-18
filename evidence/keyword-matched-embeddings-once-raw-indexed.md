---
name: Keyword search matched embeddings once raw text was indexed
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence-}
---
Once raw observations were indexed, keyword-only search matched the local-embedding mode on 470 LongMemEval-S questions (hit@5 0.951 against 0.938) at 10 ms against 131 ms median; the embedding mode changed 4 of 7 re-run retrieval results.

## Sources
- sources/repos/akitaonrails__ai-memory.md: one run per mode; the seven-question re-run is two runs; local-mode variance under investigation

## History
- 2026-11-17 b111: created from the ai-memory repo study
- 2026-11-17 f-b111: 'answers' corrected to 'retrieval results' (verifier b111, log 15799): the table is a hit@5 retrieval benchmark and no answers were generated

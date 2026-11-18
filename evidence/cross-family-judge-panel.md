---
name: Grade with a two-of-three panel from other model families
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Grade with three judges from model families other than the model under test, deciding by two of three, and check that every judge row exists before scoring.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: vote.py and check.py; costly, $280-330 per pass

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-17 b127: Sources line from the Memora repo study; statement unchanged
- 2026-11-17 f-b127: Memora Sources line removed (verifier b127, log 17674): its judges share families with the tested models and it votes over valid results only; moved to its own technique judge-panel-majority-per-subquestion

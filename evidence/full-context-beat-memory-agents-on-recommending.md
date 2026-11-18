---
name: Full-context LLMs beat memory agents on Memora recommending
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
On Memora's recommending task, budget-truncated full-context LLMs beat memory agents: GPT-5.2 scored 54.80 weekly and 53.36 quarterly against A-Mem 35.04 and 34.95. Memory agents answered with gpt-4o-mini, the LLM rows with frontier models.

## Sources
- sources/repos/geniesinc__Memora.md: paper Table 3 as reproduced in the README, recommending columns of the same rows as memory-agents-beat-truncated-full-context; 10 synthetic personas, no trial counts

## History
- 2026-11-17 f-b127: created (verifier b127, log 17671): the same table shows the reverse of memory-agents-beat-truncated-full-context on recommending, so the recall gain is task-dependent; attached as the limit beside it

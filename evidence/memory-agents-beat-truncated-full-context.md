---
name: Memory agents beat budget-truncated full context on long-term recall
kind: finding
attached_to:
  - {to: memory-must-beat-raw-history, as: evidence+}
---
On Memora weekly recall, memory agents A-Mem (71.82) and LangMem (71.16) beat full-context LLMs truncated to a budget (best 27.50); by quarterly the gap shrank (40.78 against 23.39). Memory agents answered with gpt-4o-mini.

## Sources
- sources/repos/geniesinc__Memora.md: paper Table 3 as reproduced in the README; 10 synthetic personas, 15 questions each for weekly and monthly, 30 for quarterly; no trial counts; LLM rows use different, frontier answer models

## History
- 2026-11-17 b127: created from the Memora repo study; no conflicts line with memory-trades-accuracy-for-cost, whose claim holds only when history fits the window, which here it did not
- 2026-11-17 f-b127: limit attached beside it (verifier b127, log 17671): on the same table's recommending columns full-context LLMs beat the memory agents (full-context-beat-memory-agents-on-recommending), so the gain is task-dependent
- 2026-11-19 b168: moved from keep-loaded-context-small to memory-must-beat-raw-history (promotion pass): once history outgrows a truncation budget memory agents won on recall, the condition under which memory pays

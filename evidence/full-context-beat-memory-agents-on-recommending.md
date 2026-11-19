---
name: One full-context LLM beat two memory agents on Memora recommending
kind: finding
attached_to:
  - {to: memory-must-beat-raw-history, as: mixed}
  - {to: keep-loaded-context-small, as: evidence-}
---
On Memora's recommending columns, GPT-5.2 with truncated full context (54.80, 51.12, 53.36) beat A-Mem (35.04, 37.52, 34.95) and LangMem (48.88, 44.08, 33.85), but Claude Sonnet 4.5 fell below LangMem weekly (43.62); memory agents used gpt-4o-mini.

## Sources
- sources/repos/geniesinc__Memora.md: paper Table 3 as reproduced in the README, recommending columns of the same rows as memory-agents-beat-truncated-full-context; 10 synthetic personas, no trial counts

## History
- 2026-11-17 f-b127: created (verifier b127, log 17671): the same table shows the reverse of memory-agents-beat-truncated-full-context on recommending, so the recall gain is task-dependent; attached as the limit beside it
- 2026-11-18 f-fix-b131: name and statement scoped to the rows shown; Claude Sonnet 4.5 fell below LangMem weekly, so full-context LLMs did not beat memory agents as a class (verifier fix-b131, log 18496)
- 2026-11-19 b168: moved from keep-loaded-context-small to memory-must-beat-raw-history (promotion pass): a memory-against-full-context comparison, about the build-or-not choice, not what is loaded every turn
- 2026-11-19 f-b168: verifier b168 (log 22420): evidence- attachment on keep-loaded-context-small restored, as kept for memory-trades-accuracy-for-cost
- 2026-11-19 f-b168: verifier b168 (log 22420): on memory-must-beat-raw-history changed from evidence+ to mixed: the arms used different readers and one full-context row fell below a memory agent

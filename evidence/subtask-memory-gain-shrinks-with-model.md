---
name: Step-keyed memory raised SWE-bench pass rate, less for stronger models
kind: finding
attached_to:
  - {to: retrieve-by-current-step, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
On SWE-bench Verified, subtask-keyed memory raised average Pass@1 across four backbones from 51.4 to 56.0; per backbone +5.6, +6.8, +3.9 and +2.3, shrinking as the model got stronger.

## Sources
- notes/items/arxiv-org-abs-2602-21611.md: one benchmark and scaffold, three seeds over shuffled orders; no token, cost or latency reported

## History
- 2026-11-16 b58: created from the subtask-level memory paper (arXiv 2602.21611)
- 2026-11-19 b168: attached to memory-must-beat-raw-history as mixed (promotion pass): cross-task memory, where raw history cannot be sent, beat no memory, but less as the model got stronger
- 2026-11-19 f-owner: owner ruling 2026-11-19; verifier b168 (log 22427): detached from memory-must-beat-raw-history: it compares memory with no memory, not with raw history sent whole; kept on retrieve-by-current-step (its b58 origin) and ablation-ladder

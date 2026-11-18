---
name: Whole consolidated memory at start beat per-turn top-5 retrieval
kind: finding
attached_to:
  - {to: give-small-lesson-set-whole-at-start, as: evidence+}
---
On AppWorld, injecting the whole consolidated memory at task start scored 60.2 mean success, against 52.0, 54.3 and 51.7 for per-turn top-5 retrieval by BM25, embeddings or random pick, and 49.5 for unconsolidated whole memory.

## Sources
- sources/repos/illuin-tech__daedalus.md: blog tables.ts; GPT-5.4-mini agent, five runs; the three retrieval policies are within error of each other

## History
- 2026-11-17 b132: created from the DAEDALUS repository

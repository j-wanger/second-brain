---
name: Batched concurrent proposals cut wall-clock time and raised held-out scores
kind: finding
attached_to:
  - {to: batched-reflective-proposals, as: evidence+}
---
Proposing several candidates per step and evaluating them concurrently cut prompt-search wall-clock time about 3 to 4x at 16-way parallelism and raised held-out scores at equal budget: LiveBench-Math 68.9% to 72.1%, HoVer 49.0% to 60.0%.

## Sources
- sources/repos/gepa-ai__gepa.md: parallel-proposals post; two tasks, the best setting per task reported, seeds not stated; speedup bounded by the evaluation worker pool

## History
- 2026-11-17 b127: created from the GEPA repo study; a measured result about batched-reflective-proposals
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; it compares batched with one-at-a-time proposals, not search with and without an archive; it bears on how well the batched-proposal technique works); attached to batched-reflective-proposals as evidence+

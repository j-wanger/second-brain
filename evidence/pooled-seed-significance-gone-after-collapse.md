---
name: Pooled significance survived a task-clustered test but not majority collapse
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On 22 tasks x 3 seeds, a memory comparison's pooled Holm p 0.000246167182922 held under an exact task-clustered test (Holm p 0.03662109375) but not under majority collapse (Holm p 0.1953125); one of three seeds alone was significant.

## Sources
- sources/repos/iroiro147__dreambench-swe.md: CLUSTERED-STATS.md; the exact trap-clustered sign/permutation test still gave Holm p 0.03662109375; one cell missing

## History
- 2026-11-17 b133: created from the DreamBench-SWE repo study
- 2026-11-18 f-b133: name and statement no longer say significance vanished once seeds were clustered by task; the task-clustered test kept it, only majority collapse and two of three per-seed tests lost it (verifier b133, log 18306)

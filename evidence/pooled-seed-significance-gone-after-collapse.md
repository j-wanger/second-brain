---
name: Significance pooled over seeds vanished once seeds were clustered by task
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On 22 tasks x 3 seeds, a memory comparison had pooled Holm p 0.000246167182922, but collapsing each task's seeds by majority gave Holm p 0.1953125, and only one of three seeds was significant alone.

## Sources
- sources/repos/iroiro147__dreambench-swe.md: CLUSTERED-STATS.md; the exact trap-clustered sign/permutation test still gave Holm p 0.03662109375; one cell missing

## History
- 2026-11-17 b133: created from the DreamBench-SWE repo study

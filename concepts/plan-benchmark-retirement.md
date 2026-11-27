---
name: "Revisit a reused benchmark when its usefulness weakens"
aliases: [benchmark lifecycle, benchmark saturation]
kind: process
parent: null
theme: evaluation
io: {input: "a fixed benchmark in use", operation: "revisit the benchmark when exposure, repeated tuning, saturation or changing product needs weaken it", output: "a kept, refreshed, supplemented or retired benchmark"}
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "judge-eval-by-signal-to-noise", type: "overlaps", why: "shared: a set that no longer separates systems has weakened usefulness; differs: that one judges an eval at one moment, this one revisits a reused set when exposure, tuning or saturation weaken it"}
  - {to: "benchmark-contamination", type: "overlaps", why: "shared: items reaching training data can inflate scores; differs: that one probes for memorised answers, this one revisits a set when possible leakage weakens its usefulness"}
---
A reused benchmark can lose usefulness through exposure, repeated tuning, saturation or changing product needs. Revisit it when these weaken it, and refresh, supplement or retire it as justified; age alone does not invalidate it.

## Implementations
- notes/items/arxiv-org-abs-2602-16763.md: a saturation study of public benchmarks recommends rotating hidden subsets or refreshing pools, and retirement criteria written at design time (unmeasured)

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: benchmark lifecycle) from findings and techniques already in the store
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); io.operation revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); io.output revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); relation why (to judge-eval-by-signal-to-noise) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); relation why (to benchmark-contamination) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.

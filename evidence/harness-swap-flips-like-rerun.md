---
name: Swapping the harness flipped no more tasks than a rerun
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On the 45 hardest SWE-bench Verified tasks, a rerun and a harness swap each flipped 13% of tasks; harness wins did not repeat (5 same, 7 opposite, p = .77), while model-swap wins did (10 of 15).

## Sources
- notes/items/arxiv-org-abs-2610-04433.md: sec. 4.2; one benchmark
- conflicts with: model-scaffold-interaction
- notes/items/testdino-com-blog-harness-overhead-benchmark.md: the post restates the result: a harness swap flips 13% of the hard tasks, the same share as a plain rerun
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: the paper's data repo restates the 13% flips for both swap and rerun, with cost per task up to 3x apart

## History
- 2026-11-16 b18: created from What Does a Harness Buy?
- 2026-11-16 f-b18: first-run-and-whole-bands detail moved to first-run-is-the-score (verifier b18)
- 2026-11-16 b40: Sources line from TestDino's harness overhead benchmark
- 2026-11-17 b108: Sources line from the paper's data repo

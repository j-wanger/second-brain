---
name: An automatically evolved harness gained 7 points with the model fixed
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With the model fixed, ten rounds of automatic harness evolution raised pass@1 from 69.7 to 77.0 on 89 terminal tasks, above a hand-built harness at 71.9; one seed, greedy best-ever selection, no intervals.

## Sources
- notes/items/arxiv-org-abs-2604-25850.md: Agentic Harness Engineering tables 1-3; k=2 rollouts, about 32 hours, no dollar cost
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: the AHE repo: evolve.py runs ten iterations on all 89 tasks with k=2; evolved and reported on the same tasks, best iteration, no significance test
- sources/repos/THU-Agent__continual-harness-evolution.md: a vendored copy of the AHE README repeats the 69.7 to 77.0 claim; not re-run by this study
- sources/repos/china-qijizhifeng__agentic-harness-engineering.md: the deeper repo study: README restates the paper; transfer to SWE-bench-verified and four models shown only as figures

## History
- 2026-11-16 b17: created from Agentic Harness Engineering
- 2026-11-16 b21: Sources line from the AHE repo; statement unchanged
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
- 2026-11-17 b118: Sources line from the AHE repo study; statement unchanged

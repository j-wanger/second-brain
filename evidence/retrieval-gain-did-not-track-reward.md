---
merged_into: retrieval-metrics-rose-reward-barely-moved
name: Much better retrieval came with a small, uncorrelated reward gain
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
A code-search tool raised retrieval precision at ten from 0.095 to 0.313 and recall from 0.120 to 0.272 on 329 task pairs, but retrieval gain did not significantly track reward gain (rho +0.1295, p 0.1533).

## Sources
- sources/repos/sourcegraph__CodeScaleBench.md: TECHNICAL_REPORT.md; the correlation rests on only 2 tasks with both retrieval sides, and the numbers were corrected after a path-normalization error

## History
- 2026-11-18 b157: created from the CodeScaleBench repo study
- 2026-11-18 m-b155: merged into retrieval-metrics-rose-reward-barely-moved (b155, the same CodeScaleBench retrieval-versus-reward result, there from the author's monograph)

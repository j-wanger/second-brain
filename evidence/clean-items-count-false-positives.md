---
name: "Add size-matched clean items so any finding on them is a false positive"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Include size-matched clean items with no defect, such as PRs with no later fix, in a reviewer benchmark; any finding reported on them counts as a false positive.

## Sources
- notes/items/arxiv-org-abs-2509-01494.md: Sec 3.1, SZZ-filtered clean PRs
- sources/repos/ZZR0__SWRench.md: a separate judge prompt for clean PRs asks whether the review approved it and rates each false-positive point's severity 1-10

## History
- 2026-11-16 b55: created, from the SWR-Bench paper note
- 2026-11-17 b109: Sources line from the SWRBench repo study

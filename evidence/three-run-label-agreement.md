---
name: "Keep a model-extracted label only if three runs agree"
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
When a model extracts ground-truth labels, run the extraction three times and keep an item only if all three runs agree.

## Sources
- notes/items/arxiv-org-abs-2509-01494.md: Sec 3.1 change-actions
- sources/repos/ZZR0__SWRench.md: the released dataset code dropped cross-run agreement, a comment saying it filtered out too many PRs, and keeps PRs with max defect severity of 3 or more instead (unmeasured)

## History
- 2026-11-16 b55: created, from the SWR-Bench paper note
- 2026-11-17 f-b109: Sources line from the SWRench repo (verifier b109, log 15536), moved from check-the-scoring-instrument: the released code dropped three-run agreement

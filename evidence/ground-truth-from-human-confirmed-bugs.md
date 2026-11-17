---
name: Build review ground truth from human-confirmed bugs
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
---
Take review ground truth from bugs humans confirmed: those flagged in review before merge, and those a later fix PR traces back to the inducing PR with git blame; score findings against them, not similarity to human comments.

## Sources
- notes/items/arxiv-org-abs-2610-13668.md: Section 3; 37 of 40 sampled bugs were valid; findings matched by a three-model LLM panel; precision not measured
- notes/items/gh-malusamayo-crbugbench.md: CRBugBench's 995 tasks take ground truth from a later issue and fix (500) or a human review comment (495); source paper not found
- notes/items/arxiv-org-abs-2603-11078.md: git blame on the lines an issue fix removed finds the adding commits, each mapped to one PR; bugs spanning several PRs dropped
- sources/repos/ZZR0__SWRench.md: an LLM extracts defects an early commit in the PR introduced, a non-author reviewer raised and a later commit fixed; code drops entries whose defect commit postdates PR creation

## History
- 2026-11-16 b65: created from the code review agent bug-detection benchmark
- 2026-11-17 b68: Sources line from CRBugBench
- 2026-11-17 b74: Sources line from CR-Bench
- 2026-11-17 b109: Sources line from the SWRBench repo study

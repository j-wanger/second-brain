---
name: Diff-only review beat review with file content or full context
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
  - {to: diff-only-review-misses-outside-knowledge, as: evidence-}
---
On a code review benchmark judged against human reviewers' comments, model reviewers scored best given only the diff, worse given the diff plus file content, and worst given full context; the ordering was stable across runs and a second judge.

## Sources
- sources/repos/FoundryHQ-AI__swe-prbench.md: README; per-config numbers are in the paper, not the repo; ground truth is only what human reviewers raised

## History
- 2026-11-17 b94: created from the SWE-PRBench repo note

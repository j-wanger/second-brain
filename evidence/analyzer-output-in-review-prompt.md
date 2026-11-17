---
name: Give the reviewer the analyzer's output and keep the two apart
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
Run a static analyzer over the changed files, put its output in the model reviewer's prompt under a size cap, and have the model mark which issues came from the analyzer and which are its own.

## Sources
- sources/repos/ZZR0__SWRench.md: hybrid_review.py, pylint output capped near 100000 characters; unmeasured in the repo

## History
- 2026-11-17 b109: created from the SWRBench repo study

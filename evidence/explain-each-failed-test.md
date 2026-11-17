---
name: Explain each failed test in one line before the rewrite
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Run the code on its given tests, have a model write for each failed test why the code did not pass it, give that to the rewriter for a fixed number of iterations, and stop early when all tests pass.

## Sources
- notes/items/gh-zou-group-textgrad.md: TextGrad leetcode_testtime_with_supervision.py; no clean ablation against raw test output (the note's inference)

## History
- 2026-11-17 b73: created from the TextGrad repo study

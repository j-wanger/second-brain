---
name: Steer a retry loop on visible tests; score on hidden ones only
aliases: [given tests vs hidden test]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Each loop step runs generated code against the task's visible example tests and moves on only when they fail; the hidden test is used for the score only, so the grader never steers the loop.

## Sources
- notes/items/arxiv-org-abs-2407-01502.md: the paper's baseline loops in code, with pass_at_k defaulting to 1
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench scores hidden tests after each step and logs them to a sidecar file, never feeding them back
- notes/items/arxiv-org-abs-2304-05128.md: MBPP setting shows 1 of 3 tests to the repair loop and grades on the 2 hidden ones
- notes/items/gh-floridsleeves-llmdebugger.md: LDB debug() repairs on given_tests and grades once on the hidden test set

## History
- 2026-11-16 b9: created from AI Agents That Matter
- 2026-11-16 b13: Sources line from SpecBench; statement unchanged
- 2026-11-16 b49: Sources line from Self-Debugging; statement unchanged
- 2026-11-16 b53: Sources line from the LDB repo

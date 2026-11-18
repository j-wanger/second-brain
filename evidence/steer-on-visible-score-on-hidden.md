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
- sources/repos/FloridSleeves__LLMDebugger.md: ldb.py debugs one random failing visible test per iteration, up to 10, and runs hidden tests once visible pass or at the last iteration
- sources/repos/WecoAI__SpecBench.md: only public tests enter the workspace; private tests run after each step, recorded, never shown
- sources/repos/VectorSpaceLab__AgentSWE.md: the builder iterates on a few visible dev cases; its frozen delivery is scored on held-out cases

## History
- 2026-11-16 b9: created from AI Agents That Matter
- 2026-11-16 b13: Sources line from SpecBench; statement unchanged
- 2026-11-16 b49: Sources line from Self-Debugging; statement unchanged
- 2026-11-16 b53: Sources line from the LDB repo
- 2026-11-17 b94: Sources line from the LDB repo note
- 2026-11-17 b108: Sources line from the SpecBench repo
- 2026-11-17 f-b108: Sources line from the AgentSWE repo (verifier b108, log 15381), moved from few-visible-examples-for-builders

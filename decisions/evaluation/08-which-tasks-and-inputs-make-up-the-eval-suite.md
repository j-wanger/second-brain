---
id: evaluation/8
theme: evaluation
question: Which tasks and inputs make up the eval suite
status: proposed
ideas:
- bad-runs-become-regression-cases
- keep-eval-tasks-comparable-in-size
- plant-a-fault-to-run-the-recovery-path
- structured-synthetic-eval-inputs
---
**Default:** Turn real runs that went wrong into test cases and re-run later versions against them [[bad-runs-become-regression-cases]]. Build synthetic inputs over dimensions chosen to target failures, not by asking a model for test queries [[structured-synthetic-eval-inputs]]. Keep tasks comparable in size [[keep-eval-tasks-comparable-in-size]]. To test the verify-and-fix path, plant a plausible fault the agent will not notice while working but the check will catch [[plant-a-fault-to-run-the-recovery-path]].
**Why:** Unstructured generation gives generic, repetitive, happy-path cases that miss the failures that matter [[structured-synthetic-eval-inputs]]; on a much larger task a score mostly measures its size [[keep-eval-tasks-comparable-in-size]]; a capable agent usually passes first try, so its recovery path rarely runs [[plant-a-fault-to-run-the-recovery-path]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet

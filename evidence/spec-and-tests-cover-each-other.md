---
name: Check instruction and tests against each other both ways
kind: technique
attached_to:
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
Before admitting a task, check that what its tests check follows from the instruction, project contract or relevant conventions, and expose material instructed requirements left untested; a clearly limited check can stand.

## Sources
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench 2.0 runs this as an LLM check tool; its binding checks are oracle runs and CI
- notes/items/gh-cooperbench-cooperbench.md: SPEC_AUDIT.md: each hidden assertion a strong reasoner could not derive from the spec is arbitrary (state it in the spec as a contract) or derivable (change nothing); a statement that names reference internals leaks
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: the generator prompt requires the constraint to describe every externally observable behaviour its test verifies, without implementation guidance

## History
- 2026-11-16 b17: created from Terminal-Bench 2.0
- 2026-11-16 b27: Sources line from the CooperBench repo
- 2026-11-17 b91: Sources line added, from the SWE-Gate repository
- 2026-11-17 b120: Sources line from the CooperBench repo study; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16814): CooperBench repo Sources line removed; notes/items/gh-cooperbench-cooperbench.md already cites the same SPEC_AUDIT.md question
- 2026-11-19 b170: moved from score-each-demand to task-instruction-matches-hidden-tests (consolidation): member of the new idea task-instruction-matches-hidden-tests: the new idea's own check; task construction, not scoring each demand in an output
- 2026-11-27 evaluation closeout: statement revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.

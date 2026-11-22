---
type: feature
name: "Parallel batch lanes with code merge and merge repair"
project: second-brain
status: built
implemented_in: ["scripts/batch.py", "scripts/workflows/lanes-ingest.js"]
governed_by:
  - {concept: agent-per-working-copy, status: met, how: "Each batch and the fix lane run in their own git worktree and branch, merged on their own.", check: "./sb batch lane"}
  - {concept: guard-the-boundary-out-of-reach, status: met, how: "Main's code, not the lane's, closes and merges: merge refuses a lane touching paths outside the store or whose manifest outcome is not complete.", check: "scripts/batch.py"}
  - {concept: parallel-tasks-collide-in-shared-files, status: partial, how: "INDEX and hub lists are regenerated after merge, store text is union-merged and exact duplicate lines dropped; cross-lane duplicate ideas and evidence are left to a merge-repair agent.", check: "./sb batch merge"}
  - {concept: single-writer-agents, status: partial, how: "Four resolvers write one store at once, a conscious trade for speed; one writer per lane, and the merge-repair agent reconciles overlaps. Outside evidence that many parallel writers can finish large work (parallel-writers-built-a-compiler) also shows them overwriting each other on one shared failure, the case the merge repair handles here.", check: "none"}
  - {concept: own-unchecked-output-compounds, status: met, how: "Every merge-repair commit is judged by verifiers the next round (m-<B>), including whether trims lost a claim, hedge or number.", check: "./sb batch vcount m-b155"}
  - {concept: cap-parallel-agents-at-the-constraint, status: gap, how: "Four lanes is a constant, not set from the scarce resource (verifier time, merge repair, token budget).", check: "none"}
---
Each round runs four batch lanes and a fix lane in git worktrees cut from main; code merges them, regenerates the index and lints, and a merge-repair agent fixes overlaps and cross-lane duplicates.

## Gaps
- parallel-tasks-collide-in-shared-files: cross-lane duplicates depend on a model repair.
- single-writer-agents: parallel resolvers write one store; conflicts are repaired after the fact.
- cap-parallel-agents-at-the-constraint: the lane count is fixed, not derived.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-22 r: re-checked against counter-evidence parallel-writers-built-a-compiler; stays partial

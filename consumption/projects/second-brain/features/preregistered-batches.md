---
type: feature
name: "Batches written down before they run"
project: second-brain
status: built
implemented_in: ["runs/"]
governed_by:
  - {concept: preregister-runs-keep-failures, status: met, how: "Lint fails a batch where a planned source has no log line.", check: "./sb lint --batch"}
  - {concept: fork-state-per-stage, status: met, how: "A commit before and after each batch; the verifier diffs from the start commit, so one bad batch can be reverted alone.", check: "git log"}
  - {concept: planted-ground-truth, status: partial, how: "Some sources have expected outcomes, written before the run and hidden from the agent; set by hand and few.", check: "expectations file, scored after each batch"}
---
Each batch is recorded with its sources, process version and start commit before it starts, and committed before and after.

## Gaps
- planted-ground-truth: Some sources have expected outcomes, written before the run and hidden from the agent; set by hand and few.

## History
- 2026-11-16 s2: created from the process audit

---
type: feature
name: "Batches written down before they run"
project: second-brain
status: built
implemented_in: ["runs/"]
governed_by:
  - {concept: preregister-runs-keep-failures, status: met, how: "Lint fails a batch where a planned source has no log line.", check: "./sb lint --batch"}
  - {concept: fork-state-per-stage, status: met, how: "A commit before and after each batch; the verifier diffs from the start commit, so one bad batch can be reverted alone.", check: "git log"}
  - {concept: planted-ground-truth, status: partial, how: "13 sources in b4-b6 had expected targets, written before the run and kept outside the repo; 13 of 13 reached them. Set by the orchestrator, lenient, and few.", check: "review/planted-b4-b6.md"}
---
Each batch is recorded with its sources, process version and start commit before it starts, and committed before and after.

## Gaps
- planted-ground-truth: expectations set by the orchestrator, not the owner; lenient; 13 sources.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-16 f5: planted test scored (review/planted-b4-b6.md)

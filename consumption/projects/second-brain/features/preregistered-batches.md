---
type: feature
name: "Batches written down before they run"
project: second-brain
status: built
implemented_in: ["runs/", "scripts/batch.py", "scripts/lint.py"]
governed_by:
  - {concept: preregister-runs-keep-failures, status: met, how: "batch open commits runs/<B>.json (sources, start commit) before work and refuses to replace an existing manifest; close records the outcome, failures included; lint --batch fails when a preregistered source has no log line or a log line cites a source outside the manifest.", check: "./sb lint_selftest"}
  - {concept: guard-fails-closed, status: met, how: "The required set is the manifest, not what ran: lint --batch fails any planned source with no log line, and merge refuses a lane whose outcome is not complete.", check: "./sb lint --batch b165"}
  - {concept: record-harness-version, status: met, how: "Each manifest records sha256 of PROCESS, EXTRACT, VERIFY, FIX, lint, batch, store and the lanes workflow, plus mode and model.", check: "scripts/batch.py"}
  - {concept: fork-state-per-stage, status: partial, how: "A commit before and after each batch, but union merges and cross-lane merge repairs span lanes, so one bad batch can no longer be reverted alone.", check: "git log"}
---
Each batch is preregistered in runs/<B>.json with its sources, harness hashes and start commit, committed before it starts, and closed with its outcome by code.

## Gaps
- fork-state-per-stage: union merge and merge repair span lanes; revert-alone is false.

## Wanted demoted ideas
- required-set-from-pinned-source (technique on guard-fails-closed): it is the rule lint --batch follows, taking the required sources from the committed manifest rather than from the log lines present.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-16 f5: planted test scored (review/planted-b4-b6.md)
- 2026-11-18 r1: re-modelled as built: harness hashes recorded; planted tests moved to planted-tests; fork-state-per-stage partial after union merges
- 2026-11-22 r: preregister-runs-keep-failures gap to met: open refuses overwrite, lint catches unplanned sources (selftest case)

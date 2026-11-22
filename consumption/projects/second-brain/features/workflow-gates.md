---
type: feature
name: "Workflow gates and stop rules held by code"
project: second-brain
status: built
implemented_in: ["scripts/workflows/lanes-ingest.js", "scripts/batch.py"]
governed_by:
  - {concept: limits-outside-the-agent, status: met, how: "Range, lane count, token budget guard and stop rules live in the workflow script; agents cannot enqueue work or change them.", check: "scripts/workflows/lanes-ingest.js"}
  - {concept: answers-code-reads-go-through-typed-tools, status: met, how: "Agents return schema-typed results; gates read the JSON and exit codes that main's batch.py prints, not agent prose.", check: "scripts/batch.py"}
  - {concept: guard-fails-closed, status: met, how: "A dead verifier, a refused lane, lint left unclean, or a failed sign-off pull stops the run; continuing on stale sign-offs needs staleSignoffsOk and is recorded on the round.", check: "scripts/workflows/lanes-ingest.js"}
  - {concept: no-weighted-composite-score, status: partial, how: "The stop rule pools wrong and missed into one bad rate (above 0.3 twice); a layer leak weighs the same as a placement slip.", check: "scripts/batch.py"}
  - {concept: spend-before-the-run, status: partial, how: "The budget guard stops before a round, never mid-run; but batch lane force-removes an existing worktree, so a kept lane restarts cold.", check: "scripts/batch.py"}
---
A workflow runs rounds of extract, resolve, verify, fix and merge; low-effort clerk agents run main's batch commands, and every gate reads exit codes and code-printed JSON. Diagnoses are recorded per round.

## Gaps
- no-weighted-composite-score: one pooled bad rate gates the run.
- spend-before-the-run: re-cutting a lane discards its committed work.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-22 r: guard-fails-closed partial to met: failed sign-off pull stops the run

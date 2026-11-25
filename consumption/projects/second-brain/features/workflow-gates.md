---
type: feature
name: "Workflow gates and stop rules held by code"
project: second-brain
status: built
implemented_in: ["review/workflows/ingest-one.js", "scripts/batch.py", "scripts/completion.py", "scripts/workflows/lanes-ingest.js"]
governed_by:
  - {concept: limits-outside-the-agent, status: met, how: "Range, lane count, token budget guard and stop rules live in the workflow script; agents cannot enqueue work or change them.", check: "scripts/workflows/lanes-ingest.js"}
  - {concept: answers-code-reads-go-through-typed-tools, status: met, how: "Agents return schema-typed results; gates read the JSON and exit codes that main's batch.py prints, not agent prose.", check: "scripts/batch.py"}
  - {concept: guard-fails-closed, status: met, how: "A dead verifier, a refused lane, lint left unclean, or a failed sign-off pull stops the run; continuing on stale sign-offs needs staleSignoffsOk and is recorded on the round.", check: "scripts/workflows/lanes-ingest.js"}
  - {concept: no-weighted-composite-score, status: met, how: "vcount reports level-B wrong verdicts (support, use, layer, kind, placement), level-C wrong verdicts (retrieval, wording, extraction) and missed items as separate rates; the run stops on level B above 0.3 twice running or missed above 0.15 twice running, each with its own streak; level C never stops it (the fix lane handles it). Level A (a signed statement changed) is a lint error.", check: "./sb batch vcount b131"}
  - {concept: spend-before-the-run, status: partial, how: "The budget guard stops before a round, never mid-run; but batch lane force-removes an existing worktree, so a kept lane restarts cold.", check: "scripts/batch.py"}
---
A workflow runs rounds of extract, resolve, verify, fix and merge; low-effort clerk agents run main's batch commands, and every gate reads exit codes and code-printed JSON. Diagnoses are recorded per round.

## Gaps
- spend-before-the-run: re-cutting a lane discards its committed work.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-22 r: guard-fails-closed partial to met: failed sign-off pull stops the run
- 2026-11-22 r: no-weighted-composite-score partial to met: stop rule split by cost level
- 2026-11-25: the active path is review/workflows/ingest-one.js (one batch: resolve, two verifiers, fix, final-state check), and it never decides success: `./sb batch audit B` does (revision binding, merged-file checks, completion of repairs). The parallel-lanes workflow (scripts/workflows/lanes-ingest.js) is inactive: the sandbox blocks worktrees and its full flow is not integration-tested; the stop rules described above are its, kept for when it is re-enabled.

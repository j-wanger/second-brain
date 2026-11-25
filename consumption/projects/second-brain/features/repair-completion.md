---
type: feature
name: "A batch's repairs count as complete only when its final state is checked"
project: second-brain
status: partial
implemented_in: ["scripts/completion.py", "scripts/batch.py", "review/workflows/ingest-one.js", "VERIFY.md", "site/template.html"]
governed_by:
  - {concept: bind-check-to-hash, status: met, how: "batch fix pins the repaired commit as review/targets/B.final.json; final-state verdicts must name that full hash; the audit recomputes obligations between the review target and the final target, and checks that no judged or repaired path changed after it (commits, index, working tree).", check: "scripts/tests/test_batch.py"}
  - {concept: grade-by-world-evidence, status: met, how: "ingest-one.js never reports success (status pending-audit); ./sb batch audit B recomputes binding, merged verdicts, final state, retrieval packets and lint from the repository instead of the agents' reported commit or lint_ok.", check: "scripts/tests/test_ingest_one.mjs"}
  - {concept: guard-fails-closed, status: met, how: "A missing, misspelt or unknown binding or retrieval field fails the audit unless the batch is listed as an explicit exemption; a git command that cannot read a commit raises instead of reading as no change.", check: "scripts/tests/test_batch.py"}
  - {concept: grader-surfaces-uncertainty, status: met, how: "An unclear original judgment stays unresolved after a no-op repair (unresolved_original); the Atlas shows verifier: unclear, never fixed.", check: "scripts/tests/test_batch.py"}
  - {concept: tool-output-states-its-limits, status: met, how: "batch_status states its scope (lint, fixgap and retrieval packets run only by ./sb batch audit, not at build); the Atlas chip says repair confirmed at this build and not a full audit; retrieval packets say they are material supplied, not proof of reading.", check: "scripts/tests/test_batch.py"}
  - {concept: own-unchecked-output-compounds, status: partial, how: "A fixer's repairs are judged by a final-state verifier before the batch counts as complete. One real batch has run the final stage (b191: 2 obligations, both resolved, audit exit 0), but that verifier is the same model family as the fixer, and in b191 it confirmed a repair both original verifiers had already described, so it has not yet been shown to catch anything they missed.", check: "sources/runs/run-b191-e1.md"}
---
A batch's repairs count as complete only when a final-state check, bound to the exact repaired commit, resolves every recomputed obligation and nothing it judged has changed since; otherwise they read as recorded, failed or unclear.

## Choice
- Purpose served (project.md): the owner signs off ideas the store states correctly, so a repair claimed by an agent must not read as a correct statement.
- Chosen: a separate final target and recomputed obligations (every wrong or missed finding plus every content path changed between the review and final targets), judged by a final-state verifier, confirmed by the audit.
- Alternative considered: trust the fixer's report and the fixgap line match (the previous rule, under which a fix line labelled an item "fixed"). Rejected because it graded the maker's report, not the resulting state.
- Trade-off: one more verifier pass per batch with repairs. Without a valid final-state check, repairs remain "repair recorded, not verified" in the Atlas; the Atlas can confirm repairs from valid final-state records and freshness alone, while overall batch completion still requires the orchestrator's actual `./sb batch audit`.
- Changes when: a real batch shows the final stage catching nothing that the original verifiers plus fixgap did not, over enough batches to bound that rate; then the stage could run on a sample.
- Agreed versus proposed: all six governing ideas are directly agreed with their current text (./sb coverage, 2026-11-25). Their home decisions (verification/4, verification/5, verification/7, agent-boundaries/6, context-engineering/5) are proposed, not agreed.

## Check runs
- scripts/tests/test_batch.py, orchestrator's runs: 141/141, exit 0, at 9dd37676; 142/142, exit 0, at ee44b4c9 (cases final:, r16, r17, unclear original, r12 #3, retrieval fail-closed, batch_status scope and git failure).
- Reviewer (R22), independently at 9dd37676: 140/141. The one failure was a test assertion still expecting the old batch_status scope wording; it passed in a focused rerun of that case. Not one uninterrupted 141/141 run.
- scripts/tests/test_ingest_one.mjs: 13/13, exit 0, at 9dd37676; reviewer re-run 13/13.
- All of the above are fixture tests of the mechanism.
- Real run: b191 (E1), sources/runs/run-b191-e1.md: final stage run on 2 obligations, both resolved at 899c0871; ./sb batch audit b191 exit 0, every check ok (review/runs/b191-audit-2.json). Reviewed and amended before verification; n = 1.
- scripts/tests/test_batch.py 160/160 exit 0 at 90562387 (adds content coverage, material freshness footprint and fail-closed start-commit controls); test_ingest_one.mjs 17/17 (resume cases).

## Gaps
- own-unchecked-output-compounds: the final-state verifier is the same model family as the fixer; one real batch (b191) ran the final stage and it caught nothing the original verifiers had not; no rate can be estimated from one batch.

## History
- 2026-11-25: created as the self-application example (review/completion-checklist.md D1), following the project-use sequence in consumption/README.md
- 2026-11-25: measured feedback from b191 (sources/runs/run-b191-e1.md); content coverage and the material freshness footprint added (90562387)

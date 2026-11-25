# E1: one real snapshot-v1 batch (prepared 2026-11-25, not yet run)

Purpose: show the active single-batch path working end to end on a meaningful source, with the audit, not the workflow, deciding completion. Checklist item E1 in review/completion-checklist.md.

## Input
- Batch id: `b191` (runs/ holds b1-b190; no log line names b191).
- Source: `sources/runs/exp-verifier-remeasure.md`. A preregistered own run of 2026-11-21: re-measures VERIFY.md after the scope-lens narrowing, on 20 fresh plants in b148, with two runs per brief. No log line names it as a source, and no concept or evidence file cites it. Two feature records cite it as a check (features/batch-verifier.md, features/dual-verifier-merge.md); that is project-layer use, not ingestion.
- It bears on existing ideas: `independent-verifier` (agreed), `measure-checker-on-a-panel` (read), `remeasure-checker-on-change` (not signed). The expected actions are attach and refine on existing ideas, not new ideas. If the resolver creates a new idea anyway, the workflow stops with `needs-placement` (placement is by hand).
- Kept apart from D1: E1's input is this pre-existing run. The D1 feature (features/repair-completion.md) gets its measured feedback from E1's audit afterwards, as a separate retrospective record; that record is not an input to E1.

## Steps (orchestrator)
1. Pull owner state first if the Atlas changed (review/atlas-pulls/README.md). Working tree clean for store paths.
2. `./sb batch open b191 sources/runs/exp-verifier-remeasure.md`. Focused check before going on: runs/b191.json has `created` today, `binding: snapshot-v1`, `retrieval: packets-v1`, harness mode `single (review/workflows/ingest-one.js)`, and sha256 entries for completion.py, find.py and ingest-one.js.
3. Run the workflow `review/workflows/ingest-one.js` with args `{batch: "b191", sources: "sources/runs/exp-verifier-remeasure.md"}`. The resolver runs `./sb batch close b191`, then `./sb batch retrieval b191`; the two verifiers judge the pinned snapshot with the packets supplied; the fixer runs `./sb batch fix`; the final-state verifier judges the final target if there are obligations. The workflow returns `pending-audit` at best.
4. `./sb batch audit b191 > review/runs/b191-audit.json; echo $?`. Record the exit code and JSON in runs/b191.json (`audit: {exit, at, commit}`) and commit it. The batch is complete only on audit exit 0.
5. `./sb build`, then check the Atlas labels for b191's items against `batch_status`.
6. Hand the reviewer: the pinned targets (review/targets/b191*.json), verifier runs, retrieval packets (review/retrieval/b191/), the audit JSON and exit code.

## Expected blocked point
Main has 2 lint errors (themes do not cite two ideas the owner signed on 2026-11-22). They are blocked on owner question `theme-cite-gate`. While it is unanswered:
- `./sb batch close b191` runs the full lint (`lint --batch` adds the batch's checks to it). It still commits and pins the review target, but reports `lint_ok: false` and exits 1;
- the resolver then returns `lint_ok: false`, and ingest-one.js stops at "resolver reported lint failure", before verification (scripts/tests/test_ingest_one.mjs, case "resolver reports lint failure");
- the audit's lint check would fail too, so the audit exits 1.
So E1 cannot pass verification until the owner answers C2: running it now would stop right after close.
The run will not drop the gate, edit signed themes, or remove approvals to get a green audit. If run before the answer, the outcome is recorded as blocked on C2, with every other check's result shown.

## Success and honest failure
- Success: audit exit 0 with ingest_commit, verifier_runs, revision_binding, retrieval, completion and lint all ok.
- Honest failure: any check failing, recorded with its JSON; the batch stays open and the Atlas shows the matching label.

# E1: the owner-answer batch b191 (run 2026-11-25; audit exit 0)

Purpose: the first real snapshot-v1 batch, through the active single-batch path, implementing the store changes six owner answers of 2026-11-25 require, with the audit deciding completion. It replaces the earlier prepared input (sources/runs/exp-verifier-remeasure.md), which was the orchestrator's choice, not an owner-mandated source; b191 was never opened, so no id or history is reused.

## Input
- Batch id `b191`. Sources, the owner answer sources whose answers change store content:
  - `sources/owner/2026-11-25-answer-severity-exception-for-harness-trials-answered-3a505200b4db.md`
  - `sources/owner/2026-11-25-answer-single-report-is-a-finding-answered-c4473f015322.md`
  - `sources/owner/2026-11-25-answer-limits-detail-same-item-answered-5275e6b93a79.md`
  - `sources/owner/2026-11-25-answer-notes-and-word-cap-answered-7d3529c4ad7f.md`
  - `sources/owner/2026-11-25-answer-interrupt-mode-is-steer-answered-a78835795993.md`
  - `sources/owner/2026-11-25-answer-rerank-blend-not-a-signal-answered-0c1936bd6db3.md`
- Context for the resolver and verifiers: `review/b191-context.md` (owner wording, the pinned card context, and the orchestrator's mapping of what to change, each labelled; the mapping is guidance, not owner wording).
- Done before open, outside b191 and not E1-tested (each with its own check): PROCESS.md single-report rule; decision improving-the-harness/1 Default severity exception (`./sb decisions check` 0 errors); `sources/owner/2026-11-25-controls-follow-cost-level-notes.md`, the owner's Notes copied verbatim (every line checked present); C1 and the answer mapping (review/specs/c1-decision-signoff-bundle.md; tests listed there).
- Inside b191, exercised and verified: the hybrid-retrieval statement set to the frozen after text (lint accepts it only while the mapping holds), the close-the-production-loop severity exception, the single-report finding, removal of the duplicate pi-warden line, the Notes link on controls-follow-cost-level, and the redirect mode on busy-agent-input-steered-or-queued.
- Kept apart from D1: D1's measured feedback is a separate retrospective record from b191's audit, not one of its inputs.
- Real-run scope: no decision is agreed in the live Atlas, so b191 cannot exercise coverage binding or receipts (record_assessed reports "no agreed decision with a valid bundle"). Those branches are fixture-tested.

## Steps (orchestrator)
1. Pull owner state if the Atlas changed (review/atlas-pulls/README.md); working tree clean for store paths.
2. Preflight: `./sb lint; echo $?`. Stop here unless it exits 0.
3. `./sb batch open b191 <the six sources>`. Check runs/b191.json: created today, binding snapshot-v1, retrieval packets-v1, mode single (review/workflows/ingest-one.js), hashes for completion.py, find.py and ingest-one.js.
4. Run review/workflows/ingest-one.js with args `{batch: "b191", sources: "<the six sources>; read review/b191-context.md first"}`. The resolver closes and writes retrieval packets; two verifiers judge the pinned snapshot (with the decision-fit lens); the fixer runs `./sb batch fix`; the final-state verifier judges obligations. A `needs-placement` stop means a new idea needs its home decision by hand.
5. `./sb batch audit b191 > review/runs/b191-audit.json; echo $?`; record exit code and JSON in runs/b191.json and commit. Complete only on exit 0.
6. `./sb build`; check the Atlas labels for b191's items.
7. Update review/owner-answers-2026-11-25.md per answer with the commit and check that implements it.
8. Hand the reviewer: targets, verifier runs, retrieval packets, audit JSON and exit code.

## Success and honest failure
- Success: audit exit 0 with every check ok.
- Honest failure: any check failing, recorded with its JSON; the batch stays open and nothing is claimed implemented on its strength.

## Outcome (2026-11-25)
./sb batch audit b191 exit 0, every check ok (review/runs/b191-audit-2.json; reviewer's independent audit identical). First audit exit 1 kept (review/runs/b191-audit-1.json). Run history: runs/b191.json amendments and audit; review/owner-answers-2026-11-25.md; sources/runs/run-b191-e1.md.

## Brief for later batches (after b191)
The orchestrator's sources text must not widen the verifier's scope: ask for one verdict row per material log line (new, refine, partial, attach, merge), none for move, parent or none, while every content change is still inspected. b191's brief said "judge every b191 log line", which produced rows for a move line (review/runs/b191-verifier-format-correction.json).

---
type: run
id: run-b191-e1
preregistered: false
retrospective: true
provenance: "post-run write-up and analysis, made after ./sb batch audit b191 passed; nothing here was predeclared. The underlying batch b191 was itself preregistered (runs/b191.json, sources named on the command line before open, start commit 3a486089); this record's findings, counts and limits were not."
tests: [own-unchecked-output-compounds, bind-check-to-hash, grade-by-world-evidence, guard-fails-closed]
feature: repair-completion
artifacts: [runs/b191.json, review/runs/b191-audit-1.json, review/runs/b191-audit-2.json, review/runs/b191-raw/, review/runs/b191-verifier-format-correction.json, review/verify-b191.jsonl, review/verify-b191.final.jsonl, review/targets/b191.json, review/targets/b191.final.json]
status: done
---
## Question
Retrospective record (written after the run, not preregistered); the batch it describes was preregistered in runs/b191.json.

Does one real snapshot-v1 batch, run through the active single-batch path (review/workflows/ingest-one.js), reach a passing ./sb batch audit with its repairs judged at the exact repaired commit? This is the measured feedback for the repair-completion feature. It is a reviewed and amended real run, not a blind accuracy experiment.

## Design
Batch b191 implemented the store changes of six owner answers of 2026-11-25 (preregistered: runs/b191.json, opened at 42428196 with start commit 3a486089). Resolver, two independent verifiers, fixer and final-state verifier ran as workflow agents, all one model family. An independent reviewer (Codex) read every stage; its findings drove amendments recorded in the manifest. Completion was decided only by ./sb batch audit.

## Results
- First run: the resolver closed at f2491593 with batch lint failing (log lines cited three notes absent from the manifest), so the workflow stopped before any verifier. First audit exit 1 (review/runs/b191-audit-1.json); its lint passed only because the audit then ran lint without --batch.
- Harness defects found by that run and its review, fixed before verification (90562387): audit lint not batch-scoped; content changed under a non-material action (move) escaped judgment; attachment evidence judged at its parent idea was outside the freshness footprint (reproduced); dependency-source admission needed git proof; signals flagged the answer-accepted rewording; signals cache keyed by counts; severity routing not implemented in code.
- Target history: v1 f2491593, v2 416bf5ec, v3 5797c5cf (both superseded unjudged), v4 fdcb4a04 judged. v2 to v4 added reviewer-found corrections (redirect timing qualifier; a material refine line for a Sources change made under a move line), git-proven dependency sources, two proposed-decision alignments, and a workflow resume entry.
- Verification at v4: 11 material lines, two runs. Both runs: 10 correct, 1 wrong, 0 unclear, 0 missed. The wrong one (log 23641, support: an idea name dropped "credible" and "independent") was found by both verifiers; this is a verifier catch. Both runs also wrote a row for the non-material move line, because the orchestrator's brief said "judge every b191 log line" (prompt-scope error); those two rows were removed by an orchestrator-attributed format correction with the raw outputs kept.
- Repair: the fixer renamed the idea (899c0871). Obligations 2 (the wrong line and its changed file); the final-state verifier judged both resolved at 899c0871. Final audit exit 0, every check ok, footprint 9 (review/runs/b191-audit-2.json).
- Assessed additions: none recorded; no decision is agreed in the live Atlas, so coverage binding and receipts were not exercised.
- Manual catches (not verifier catches): the redirect timing qualifier (reviewer), the unjudged Sources change under a move line (reviewer, then the new content-coverage check reproduced it on the live store).
- Isolation: outside edits in the same checkout (decision, checklist, gap ledger and reviewer drafts) showed up as lint errors in the resolver's run mid-batch; drafts were moved out of the checkout until the run finished.

## Limits
- n = 1 batch, 11 material lines, 1 wrong finding, 2 obligations: no rate can be estimated; the final stage confirmed a repair both verifiers had already described, so this run does not show the final stage catching anything the original verifiers missed.
- All agents are one model family, so their errors may correlate; the reviewer is a different system but saw the orchestrator's framing.
- The run was amended four times under review before verification; its outcome measures the reviewed pipeline, not the unattended one.

# Implementation gaps from the Codex reviews (2026-11-24)

Closed (with tests):
- PARTLY CLOSED. Active ingest path (review/workflows/ingest-one.js) stops with ok:false and a stopReason when the resolver, either verifier or the fixer returns nothing or reports failure; on its nominal path it returns `ok: false, status: 'pending-audit'` (never truthy), and the orchestrator must run `./sb batch audit <B>` (exit 0) before treating a batch as done. Test: scripts/tests/test_ingest_one.mjs (7 cases).
- runs_check: verdicts must be one of correct/wrong/unclear/accept/reject; judgments need a numeric log_line (except missed/hub); EACH run must judge every material line (union no longer enough). b183-b189 each run did, and all re-audit clean. Tests: scripts/tests/test_batch.py (23 cases, incl. banana verdict and complementary coverage).
- Earlier (112b4f72): vmerge empty/single runs, final-round stop in lanes workflow, merge exits nonzero and keeps lanes on lint failure, tokens per confirmed-correct, own runs = one source, selftest fixtures and exit codes.

- 2026-11-25: batch merge validates before main. Merges, dedupe, fitcap, INDEX and lint run on a branch `merge-candidate-<base>`. Main moves only by compare-and-swap (`git update-ref main <validated> <base>`) to the exact commit that passed lint, and only when no tracked change or untracked store file is left uncommitted after validation. A failing or stale candidate leaves main unchanged; the candidate and lanes are kept for repair. It refuses to start with uncommitted tracked changes or a detached HEAD. Tests: scripts/tests/test_batch.py (29 cases; the 6 new ones fail on the previous batch.py). Not exercised on a real lanes merge (the sandbox blocks worktrees).

Open (not yet done; do not mark the review closed):
- The workflow does not execute the audit itself (workflow scripts cannot run commands); completion still depends on the orchestrator running `./sb batch audit` and reading its exit code. No trusted execution boundary enforces that.
- Review evidence is not bound to the bytes reviewed: record the ingest commit hash in each verifier run and refuse a merged file whose runs judged a different commit.
- batch fix's moved-blob check is diagnostic, checks HEAD not the repair bytes, and nothing verifies the final fixed state (fix commits are only re-verified when a fix verifier is run).
- batch audit should report unclear judgments as unresolved, separate from confirmed-correct work (it lists unclear-waiting-for-owner counts but does not mark the batch as carrying them).
- Historical measure outputs before 112b4f72 used tokens per correct-or-unclear; label them historical where quoted.

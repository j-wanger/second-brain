# Implementation gaps from the Codex reviews (2026-11-24)

Closed (with tests):
- Active ingest path (review/workflows/ingest-one.js) stops with ok:false and a stopReason when the resolver, either verifier or the fixer returns nothing or reports failure; full success is only `ok: 'pending-audit'`, and the orchestrator runs `./sb batch audit <B>` (exit 0) before treating a batch as done. Test: scripts/tests/test_ingest_one.mjs (7 cases).
- runs_check: verdicts must be one of correct/wrong/unclear/accept/reject; judgments need a numeric log_line (except missed/hub); EACH run must judge every material line (union no longer enough). b183-b189 each run did, and all re-audit clean. Tests: scripts/tests/test_batch.py (23 cases, incl. banana verdict and complementary coverage).
- Earlier (112b4f72): vmerge empty/single runs, final-round stop in lanes workflow, merge exits nonzero and keeps lanes on lint failure, tokens per confirmed-correct, own runs = one source, selftest fixtures and exit codes.

Open (not yet done; do not mark the review closed):
- batch merge changes main before linting the merged result; validate a temporary merged candidate first. The printed `git reset --hard` is a manual hint, not recovery. (The lanes path is not in use while the sandbox blocks worktrees.)
- Review evidence is not bound to the bytes reviewed: record the ingest commit hash in each verifier run and refuse a merged file whose runs judged a different commit.
- batch fix's moved-blob check is diagnostic, checks HEAD not the repair bytes, and nothing verifies the final fixed state (fix commits are only re-verified when a fix verifier is run).
- batch audit should report unclear judgments as unresolved, separate from confirmed-correct work (it lists unclear-waiting-for-owner counts but does not mark the batch as carrying them).
- Historical measure outputs before 112b4f72 used tokens per correct-or-unclear; label them historical where quoted.

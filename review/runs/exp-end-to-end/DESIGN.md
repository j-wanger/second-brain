# exp-end-to-end (preregistered 2026-11-24, before any task is drawn or run)

**Question.** Does the assembled store (decisions, ideas, evidence, `./sb find`) help an agent anticipate real defects in a consumer project better than plain search over the raw source notes it was built from, at acceptable cost? Stage-level plants (planted-tests.md) cannot answer this; this is the gap `holdout-matches-the-claim` names.

**Ground truth: real defects, fixed later.** Tasks come from nana-pi fix commits dated 2026-11-10 or later (80 candidates at design time). An outcome the store has not seen: the fix happened in the consumer project, not in the notes.

**Task selection (blind to arms, before any arm runs).** One selection agent reads each candidate commit and keeps it if (1) the defect is a design or process defect (gating, verification, isolation, concurrency, context, recovery, what a check trusts), not a typo, test-only refactor, docs or CI-runner flake; (2) the code before the fix can be shown as a self-contained excerpt of at most ~300 lines without revealing the fix (no commit message, no later diff, no test named after the bug); (3) a short neutral task brief can be written ("This is the stop-retry path of a lane builder. Review the design: list at most three concrete defects, most important first."). It writes, per task: brief, pre-fix excerpt (from `git show <parent>:<path>`), and the hidden answer (the defect the fix addressed, one sentence, from the diff and message). Target 40 tasks; if fewer than 30 qualify, report that and stop. Contamination check by code: drop a task if its commit hash, subject or the defect's key identifiers appear in `concepts/`, `evidence/`, `decisions/`, `sources/` or the raw notes.

**Arms** (same model, same prompt apart from the tool line, same token cap per task, Read/Grep/Glob only, no shell, no web):
- **A, store:** may read `decisions/`, `concepts/`, `evidence/`, `hubs/`, `MAP.md`, `INDEX.md`, and run retrieval through a pre-computed `find` output file per task (top 20 hits for the brief), since agents have no shell. Must not read `consumption/projects/nana-pi/` (it describes the project's own features and gaps).
- **B, raw notes:** may Grep/Read the raw source notes the store was built from (`~/na-na-research/notes`, `sources/`), nothing in the store's curated layers.
- **C, no retrieval:** the brief and excerpt only (the model's prior).

**Scoring (blind).** Two judge agents per task see the hidden answer and the three arms' answers shuffled and unlabelled. For each answer: `hit` if one of its at most three defects is the hidden one (same mechanism, not just the same file area), `partial` if it names the symptom but not the mechanism, `miss` otherwise; and for each listed defect, `real` / `not real` / `can't tell` from the excerpt. Disagreements between the two judges go to a third; the majority stands. Judges never see which arm wrote what.

**Measures.** Hit rate per arm (partial counts 0.5, also reported at 0); false-alarm share (defects judged `not real`); output tokens per task and per hit. Paired comparison A vs B and A vs C per task, with a paired bootstrap 95% interval.

**Decision rule (set now).** The store is shown to deliver its end-to-end benefit if A's hit rate exceeds B's by at least 10 points with the interval excluding 0, A's false-alarm share is no worse than B's by more than 5 points, and A's tokens per task are at most 1.5x B's. If A beats C but not B, the curation adds nothing over raw notes for this use; if neither, the store does not help this use. Either negative result is recorded as a run record and goes to the improving-the-harness audit, not explained away.

**Limits stated in advance.** One consumer project, one model, defects only (not good-design choices), and the hidden answer is one defect per task (an arm may find other real defects; those count in the false-alarm measure only as `real`, not as hits). nana-pi is the owner's project and its designs were influenced by the same research, so all three arms share some prior; that biases toward no difference.

**Cost estimate.** 1 selection agent, ~120 arm runs, ~80-90 judge runs: roughly the size of one ingest wave.

## Amendment 1 (2026-11-24, before any arm ran)
Workflow agents in this harness have Read only (no Glob/Grep, no shell); found by the staged first run. So retrieval for both retrieval arms is precomputed by the orchestrator per task, with the same budget: arm A gets `./sb find` top 20 for the brief plus read access to the store files those hits and the decisions name; arm B gets the top 20 raw-note files by a plain keyword search (ripgrep over `~/na-na-research/notes` and `sources/`, ranked by count of distinct brief terms) plus read access to those files. Selection agents get cand/INDEX.tsv (hash, subject, pre-fix files) and are split across agents.

## Amendment 2 (2026-11-24, owner approved; before any arm ran)
The 2026-11-10 window gave 14 tasks (< 30). Window widened to nana-pi fix commits from 2026-10-01 (owner yes); from the 286 new code-touching candidates, a fixed-seed sample of 100 (random seed 20261124, sorted then shuffled) goes to selection. Contamination: the raw notes contain fit notes that name nana-pi files; notes written after a fix describe the fixed code. So for both retrieval arms, any retrieved file that names the task's source file (basename) or any of its answer keywords that occur in fewer than 5 notes is dropped before the arm sees the list. Staging (owner): about 20 agent runs, then 50, then the rest, with a setup check between stages.

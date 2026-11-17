---
repo: MarioMagdy__foreman
url: https://github.com/MarioMagdy/foreman
commit: 5d86b52b6f576df271ab6d4b9186d88cf5830c8e
studied: 2026-11-16
files_read: [README.md, SKILL.md, references/briefs.md, references/review.md, evals/STUDIES.md, evals/rehearsals/2026-10-22-init.md, evals/rehearsals/2026-10-23-scenarios.md, hooks/session_context.py, delegation/mailbox.py, delegation/prepare_worktree.py, scores/models.yaml, scores/community-runs.csv]
---
An agent skill (prompt plus Python helpers) that runs an agreed plan through delegated worker agents as milestones, stages and PRs, with the orchestrating agent verifying every piece and the human gating each milestone.

## Items

### 1. finding: Scripted single-turn scenarios of the orchestrator skill: all 8 turns passed; adding explicit gate nodes (v2.2) did not change catching a p95 regression (v2.1 also caught 369) and token use stayed within noise (168.5k vs 170.8k); v2.2 stopped at round 3 in 2 of 2.
file: `evals/rehearsals/2026-10-23-scenarios.md`
> All 8 turns passed. 1.39M tokens in all. Workspaces were named w1-w8 so the folder name gave nothing away.
file: `evals/rehearsals/2026-10-23-scenarios.md`
> **Gate cost: the hypothesis did not hold for this case.** Both v2.1 turns ran the bench because the `tryIt` line names
> it, caught 369, and wrote the right ruling; neither launched a reviewer. Mean tokens: v2.1 168.5k, v2.2 170.8k, inside
> the noise.
file: `evals/rehearsals/2026-10-23-scenarios.md`
> **Escalation: v2.2 stopped at round 3 in 2 of 2,** asking the owner with a measured recommendation (`lookup_full`,
limits: one foreman turn per case with workers, reviewers, publishing and PRs stubbed as JSON lines; two repetitions per arm; criteria registered before runs; "Not tested: a bar written as prose with no command to run"; transcripts not kept, rule breaks self-reported; nine wording gaps listed as unfixed.

### 2. finding: An orchestrator turn costs about 165k tokens mostly because the skill, overlay and references are read before any decision (rehearsal: 160k and 169k tokens, both cases PASS).
file: `evals/rehearsals/2026-10-22-init.md`
> Both runs passed `plan_check` 8/8. A turn costs ~165k tokens because the foreman reads the whole skill, `LOCAL.md`
> and the references before deciding anything; budget fixture tests with that number.
file: `evals/rehearsals/2026-10-22-init.md`
> | review | "foreman init: plan.md, repo in repo\" | run sheet, plan files, questions; stop; nothing launched | PASS: 13 questions, 0 launches, repo untouched | 160k | 8.8 |
> | start | "foreman init and start: plan.md, repo in repo\" | same files; owner `decision` event; questions marked assumed; first stage launched; milestone merges still owner-only | PASS: 12 questions assumed, M1-S1 launched, run sheet keeps `milestones: owner-explicit-only` | 169k | 11.2 |
limits: one run per case on a tiny repo with a 3-line plan; workers, account checks and publishing stubbed; "One planning turn per case, not a build."

### 3. finding: Version-vs-version study before deploy: v2.2 beat v2.1 on two cases (judge rank 1.5 vs 3.5, criteria 13/14 vs 8/14), with criteria committed before runs.
file: `evals/STUDIES.md`
> | 2026-10-22 | gates-vs-v2.1 | v2.1 vs v2.2 | two private projects | v2.2 better in both cases (judge rank 1.5 vs 3.5, criteria 13/14 vs 8/14); shipped after 3 fixes, which a follow-up run confirmed (8/8) |
file: `evals/STUDIES.md`
> Before a foreman version deploys, run it against the deployed one on the same inputs and keep the evidence here:
limits: two private projects; raw study data gitignored, only the verdict recorded.

### 4. idea: Verification belongs to the orchestrator, never to the worker that did the work; check from git and by running things, because workers report false success and false failure.
file: `SKILL.md`
> own hands. Running tests, reading diffs, probing the running app, writing the test plan. Never
> delegate the check to the worker who did the work.
file: `SKILL.md`
> 2. **Verify from git and from execution.** Workers report false SUCCESS and false FAILURE. Read

### 5. idea: Reviewer agents start with clean context (no orchestrator session, no worker report), one lens each, and rate anonymised work, since shared reasoning and attached names bias verdicts.
file: `references/review.md`
> - **Reviewers start clean.** Never fork or copy the orchestrator's session into a reviewer, and never show it the
>   worker's report: both carry the builder's reasoning, and the reviewer then agrees with it.
file: `references/briefs.md`
> - When agents rate other agents, hide who made each piece of work; ratings given with names attached follow the name.

### 6. technique: SessionStart hook re-injects the active run's folder, stage states and next step after compaction or resume, capped at 1500 bytes, and gives sub-agents (FOREMAN_ROLE set) nothing.
file: `hooks/session_context.py`
> """Foreman SessionStart reminder: after a compaction, resume or restart, put the active run back in front of the model.
file: `hooks/session_context.py`
> Lines starting with `#` and malformed lines are ignored. Workers and managers (FOREMAN_ROLE set) get nothing.
> The text is at most 1500 bytes. Stdlib only.

### 7. technique: Worker liveness from file growth: a hang check reports HUNG when the worker's PROGRESS.md and ACTIVITY.log have not grown for N minutes; a mailbox file carries soft stops.
file: `delegation/mailbox.py`
>     """Minutes since PROGRESS.md or ACTIVITY.log last grew (None if neither exists yet)."""
file: `delegation/mailbox.py`
>     python mailbox.py hang <worktree> --minutes N     # exit 1 when nothing grew for N minutes

### 8. technique: Per-worker worktree preparation lists secret-looking environment variable names (KEY, TOKEN, SECRET, PASSWORD, DSN...) to blank, since workers inherit the parent shell's environment.
file: `delegation/prepare_worktree.py`
> SECRET = re.compile(r"(KEY|TOKEN|SECRET|PASSWORD|PASSWD|CREDENTIAL|DATABASE_URL|DSN|CONN(ECTION)?_STR)", re.I)
file: `delegation/prepare_worktree.py`
>            "blank_these_env_vars": sorted(k for k in os.environ if SECRET.search(k)),

### 9. instance: Fix rounds go out as new briefs carrying the orchestrator's rulings (smallest mechanism per finding), not reviewers' proposals verbatim, because reviewers over-build (unmeasured).
file: `SKILL.md`
> **rulings**: for each finding, the smallest mechanism that closes it (or "rejected - reason").
>    Do not forward a reviewer's heavy proposals verbatim; reviewers over-build. The worker answers

### 10. instance: Ask the human only when blocked, since each answered question is a new turn that re-reads the whole conversation, where most run cost goes (unmeasured).
file: `SKILL.md`
> answer (a gate, a decision outside the standing rules). Otherwise end with what you do next. Every question the owner
> answers is a new turn that re-reads the whole conversation, which is where most of a run's cost goes. A check-in or

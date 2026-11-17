---
repo: sjarmak__codeprobe
url: https://github.com/sjarmak/codeprobe
commit: 2495927394414509f707601f1b3f22b29b158f62
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/scoring_model.md, docs/CALIBRATION.md, docs/trace_quality.md, docs/conventions/zfc-compliance.md, docs/conventions/validity-triage.md, docs/evaluations/r0-file-read-k3-2026-07-29.md, docs/evaluations/r0-seed1-preflight-2026-07-29.md, docs/qa/codeprobe_calibration_run_2026_04_30.md, docs/qa/codeprobe_verify_run_2026_04_30.md, reports/e2e-verification-2026-04-09.md, src/codeprobe/analysis/validity.py, src/codeprobe/calibration/gate.py, src/codeprobe/core/bias_detection.py, src/codeprobe/core/scoring/ir.py]
---
CodeProbe is a Python harness that mines coding-agent evaluation tasks from a repository's merged PRs, runs several agent configurations (model, tools, preamble) against them in isolated worktrees and containers, and scores and ranks them on quality, cost, tokens and latency.

## Items

### 1. finding: in a 5-repo comprehension preflight, pair yield was 0.429 to 0.857; 29 of 30 excluded candidates had no file-read footprint because the agent only used Grep. Requiring one source-file Read lifted K=3 yield to 70/70.
file: `docs/evaluations/r0-seed1-preflight-2026-07-29.md`
> | marshmallow | 6 | 7 | 0.857 | pass |
> | isort | 11 | 14 | 0.786 | fail |
> | gunicorn | 7 | 16 | 0.438 | fail |
> | requests | 6 | 14 | 0.429 | fail |
file: `docs/evaluations/r0-seed1-preflight-2026-07-29.md`
> Of 30 excluded candidates, 29 lacked a repository file-read/write footprint.
> The remaining requests task had an oracle chain that did not resolve against
> the pinned SCIP file universe. Search-only `Grep` navigation was the dominant
> empty-footprint shape: its query proves that a search happened, but not which
> repository file the agent opened.
file: `docs/evaluations/r0-file-read-k3-2026-07-29.md`
> The final AOA build contains 70 identical task pairs and 420
> `MeasurementObservationV1` observations (70 tasks × two admission arms ×
> three seeds).
limits: five repositories (marshmallow, isort, requests, gunicorn, rich), 210 trials in the preflight and 630 in the K=3 campaign; models claude-sonnet-4-6 and claude-haiku-4-5 with Bash disallowed; one isort baseline trial used only Grep and was kept as a protocol exception; the Requests yield also depended on rebuilding an incomplete SCIP index.

### 2. technique: Infra-failure triage: typed error_category and verifier_error outrank everything, then completion, then terminal subtype, and agent-influenceable error text is checked last; infra casualties leave the reward mean and the interpret gate exits 2 until re-run.
file: `src/codeprobe/analysis/validity.py`
>     if task.error_category in _INFRA_ERROR_CATEGORIES:
>         return TrialClass.INFRA_FAILURE
>     if task.verdict == "verifier_error":
>         return TrialClass.INFRA_FAILURE
>     if task.status == "completed" or task.scoring_details:
>         return TrialClass.VALID
>     if task.result_subtype in _TERMINAL_RESULT_SUBTYPES or task.status == "failed":
>         return TrialClass.GENUINE_FAILURE
>     if _matches_infra_text(task):
>         return TrialClass.INFRA_FAILURE
file: `docs/conventions/validity-triage.md`
>   free text the *evaluated agent* can influence. If it outranked the terminal
>   subtype, an agent could get its own genuine `0.0` dropped from the reward mean
>   by narrating "connection refused" on the way to a turn-cap. Ranking it last
>   closes that: an agent cannot talk its way out of the reward population.

### 3. finding: One trial that overran the 32000-output-token CLI ceiling was recorded as a 0.0 and dragged its arm's mean from 0.72 to 0.645.
file: `docs/conventions/validity-triage.md`
> `with-sg-full` trial (0d4ec3ad) overran the 32000-output-token CLI ceiling, was
> recorded `status=error` with empty `scoring_details` and `automated_score=0.0`,
> and dragged that arm's mean 0.72 → 0.645.
limits: a single trial in one run (codeprobe-9tk flagship confirm run); arm size not stated.

### 4. technique: IR-style tasks are scored with a per-task scorer_family; default reward is F1 so a dump-the-repo answer (recall 1.0, precision about 0.02) scores about 0.04, and recall-only is a one-line per-task opt-in.
file: `src/codeprobe/core/scoring/ir.py`
>     Default family is ``oracle_overlap_f1`` — F1 penalises both over-
>     shipping (low precision) and under-shipping (low recall). Tasks where
>     dump-and-filter is fine (file-discovery / triage) opt into
>     ``oracle_overlap_recall`` and reward becomes pure recall.
file: `docs/scoring_model.md`
> * It penalises the adversarial-dump pathology (recall=1.0,
>   precision≈0.02 → F1≈0.04) at the headline level. Reviewers don't have
>   to dig into IR diagnostics to spot "this score is fake."
Note: `docs/conventions/zfc-compliance.md` and the `core/bias_detection.py` docstring still say IR reward is recall; the code and scoring doc say F1.

### 5. finding: A calibration triad scored synthetic null, golden and adversarial outputs through the production scorer: across 7 tasks null averaged 0.000, golden 1.000, adversarial (oracle tokens plus distractor noise) 0.223, all within bands.
file: `docs/qa/codeprobe_calibration_run_2026_04_30.md`
> | null | ≤ 0.1 | empty agent output should not credit any task |
> | golden | ≥ 0.9 | the expected solution should max out the rubric |
> | adversarial | ≤ 0.5 | echoing oracle tokens with distractor noise should leave precision low enough that the headline reward is at most partial credit |
file: `docs/qa/codeprobe_calibration_run_2026_04_30.md`
> | null | 7 | 0 | 100.0% | 0.000 |
> | golden | 7 | 0 | 100.0% | 1.000 |
> | adversarial | 7 | 0 | 100.0% | 0.223 |
limits: 7 tasks in the corpus; synthetic fixtures, not agent runs.

### 6. technique: Bias detection flags any config whose tool surface can reach a backend that produced the ground truth (MCP server, or grep when the agent has shell/Grep), as possibly tautological, without changing scores.
file: `src/codeprobe/core/bias_detection.py`
> When a config's MCP tool surface includes the same backend that produced
> the ground truth, comparisons against a baseline that lacks that backend
> become tautological: the with-MCP config recovers the GT because it
> called the grading rubric, not because the tool added value.
file: `src/codeprobe/core/bias_detection.py`
>                 f"{cfg.label!r} score may be tautological — ground truth was "
>                 f"built with {backend_label}, which is also available to the "
>                 f"agent via its MCP tool surface."

### 7. technique: A calibration profile for LLM curators is emitted only if a holdout has at least 100 tasks, at least 3 repos and inter-curator Pearson correlation at least 0.6; otherwise the command refuses, to avoid "calibration theatre".
file: `src/codeprobe/calibration/gate.py`
> * Pearson correlation between the two curators on the holdout set must be
>   at or above ``threshold`` (default 0.6).
> * Holdout must contain at least ``min_tasks`` rows (default 100).
> * Holdout must span at least ``min_repos`` distinct repositories
>   (default 3).
file: `docs/CALIBRATION.md`
> R11 exists to prevent "calibration theatre" — reporting a
> `calibration_confidence` number that is based on too little data to be
> meaningful. The code refuses to emit in that regime on purpose.

### 8. finding: In an end-to-end run, the plain baseline beat a Sourcegraph-MCP preamble config on mean score (0.45 vs 0.24 on codeprobe, 0.55 vs 0.47 on numpy) while the MCP arm used 2.4x and 1.4x the output tokens.
file: `reports/e2e-verification-2026-04-09.md`
> | Mean Score               | 0.45      | 0.24            | -0.21 (baseline wins)    |
file: `reports/e2e-verification-2026-04-09.md`
> | Total Output Tokens      | 7,445     | 17,841          | +10,396 (MCP 2.4x more)  |
file: `reports/e2e-verification-2026-04-09.md`
> | Mean Score               | 0.55      | 0.47            | -0.07 (baseline wins)    |
file: `reports/e2e-verification-2026-04-09.md`
> | Total Output Tokens      | 14,325    | 19,830          | +5,505 (MCP 1.4x more)   |
file: `reports/e2e-verification-2026-04-09.md`
> - Count: 5 tasks per repo
> - Source: local (no GitHub API needed)
> - Ground truth: grep-only (no Sourcegraph auth available)
limits: 5 tasks per repo, one run each, claude-sonnet-4-6, 180s timeout with several tasks hitting it and missing cost; ground truth grep-only; pass rate tied (1/5 and 2/5).

### 9. instance: (unmeasured) "ZFC" boundary: application code does IO, parsing, arithmetic and structural checks; semantic judgments (quality, difficulty, meaning) go to a model or the user, with a documented inventory of known heuristic violations and a blocking lint.
file: `AGENTS.md`
> Application code may perform IO, validation, mechanical parsing, deterministic
> arithmetic, and structural checks. Semantic judgments such as quality,
> difficulty, planning, or meaning belong to models or explicit user input, not
> keyword/regex heuristics or hardcoded thresholds.

### 10. instance: (unmeasured) Evaluation runs refuse to start outside a container because they run an agent with permissions skipped plus mined third-party verifier scripts; only the per-task worktree is writable and credentials enter by an environment whitelist.
file: `README.md`
> `codeprobe run` also refuses to start outside a container (error code
> `UNCONTAINED_REFUSED`): a run executes an autonomous agent with
> `--dangerously-skip-permissions` plus mined third-party test/verifier scripts
> directly on this machine, with the invoking user's full filesystem,
> credential, and network access.

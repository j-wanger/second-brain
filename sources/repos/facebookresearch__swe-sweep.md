---
repo: facebookresearch__swe-sweep
url: https://github.com/facebookresearch/swe-sweep
commit: 5968c69a4f6407fc50d3c5e7e0601a46960c4e0d
studied: 2026-11-16
files_read: [README.md, tasks/README.md, docs/ai/plans/evaluator-deduplication.md, src/swesweep/scoring.py, tasks/swe-sweep__ruff/instruction.md, tasks/swe-sweep__ruff/task.toml, tasks/swe-sweep__ruff/agent/mini_swe_agent.yaml, tasks/swe-sweep__ruff/tests/shared/swesweep_grade.py, src/swesweep/patch_agent.py, src/swesweep/cli.py, src/swesweep/constants.py, tasks/score.py, tasks/check_shared.py, tasks/swe-sweep__ruff/tests/test.sh, tasks/swe-sweep__ruff/solution/solve.sh, tasks/swe-sweep__ruff/environment/Dockerfile, tasks/swe-sweep__ruff/tests/Dockerfile, tasks/swe-sweep__ruff/tests/swesweep_eval.json, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/concrete/reproduction_evaluation.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/utils/evaluation.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/base.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/runner_config.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/repository.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/concrete/cargo_snapshot.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/utils/managed.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/infra/container_session.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/utils/compiled.py, tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/concrete/pytest_evaluation.py, tasks/swe-sweep__arrow/instruction.md]
deepened: 2026-11-16
---
SWE-sweep is a benchmark (packaged as Harbor tasks) where a coding agent gets a large real repository at a bug-dense commit, no hint, and up to 12 hours to find and fix as many bugs as it can; each bug has a hidden test patch. Useful as a design for grading open-ended, long-horizon agent work.

## Items

### 1. technique: Per-task reward is resolved bugs / accepted bugs, gated to 0 by any regression of previously passing visible tests; test files the agent touched are reverted before grading
file: `tasks/README.md`
> hint and is asked to find and fix every bug it can within 12 hours. Every accepted bug has a
> hidden test patch; the reward is `resolved bugs / accepted bugs`, gated to 0 by any regression
> of the repository's visible test suite.
file: `tasks/swe-sweep__ruff/tests/shared/swesweep_grade.py`
>     regressions = sorted(base_pass - passed)
>     out["visible_ok"] = not regressions

### 2. instance: The benchmark score is micro-averaged over bugs (weighted by bugs per task), and the docs warn that the harness's default unweighted mean of task rewards is a different number (unmeasured)
file: `tasks/README.md`
> benchmark score is resolved bugs over all accepted bugs, i.e. the average of the task rewards
> weighted by their `n_subtasks`: `sum(reward * n_subtasks) / sum(n_subtasks)` (4,068 bugs over
> the 100 tasks). The unweighted mean of the rewards is a different number.
file: `src/swesweep/scoring.py`
>         "score_ignoring_regressions": (resolved_ignoring_regressions / graded_bugs if graded_bugs else 0.0),

### 3. technique: Grader failures are separated from agent failures: the gold-fix oracle runs on the pristine tree as an environment sentinel, and a regression there marks grader_failed and is excluded from scoring rather than scored 0
file: `tasks/README.md`
> check upstream accepted the bug on. Its visible run is on the pristine tree and must pass every
> test in `base_tests.json.gz`; one that fails is environment drift (it would count as a
> regression against every agent), reported as an evaluation error (`grader_failed = 1`, per-bug
> results kept) rather than a 0.
file: `src/swesweep/scoring.py`
>     failures = sorted({name for name, data in rows if data.get("grader_failed", 0) >= 1})

### 4. technique: The agent runs offline and its change set is captured by a collect hook as a binary git diff, then graded in a separate, network-less verifier environment
file: `tasks/swe-sweep__ruff/task.toml`
> [agent]
> timeout_sec = 43200
> network_mode = "no-network"
>
> [verifier]
> environment_mode = "separate"
> network_mode = "no-network"
file: `tasks/swe-sweep__ruff/task.toml`
> command = "mkdir -p /logs/artifacts && cd /ruff && git add -A && git diff --cached --binary baseline > /logs/artifacts/model.patch"

### 5. technique: Command output of 10000+ characters is replaced by the first and last 5000 characters, an elided-count, and a warning telling the agent to narrow the command or redirect to a file and search it
file: `tasks/swe-sweep__ruff/agent/mini_swe_agent.yaml`
>     {% if output.output | length < 10000 -%}
file: `tasks/swe-sweep__ruff/agent/mini_swe_agent.yaml`
>     If you really need to see something from the full command''s output, you can redirect output to a file and then search in that file.
file: `tasks/swe-sweep__ruff/agent/mini_swe_agent.yaml`
>     {{ output.output[:5000] }}
file: `tasks/swe-sweep__ruff/agent/mini_swe_agent.yaml`
>     {{ output.output[-5000:] }}

### 6. instance: The no-hint prompt defines what counts as a bug (expected behavior must be evident from the repo's own docs or universal expectations), bans out-of-band knowledge and test edits, and threatens a zero score for breaking green tests (unmeasured)
file: `tasks/swe-sweep__ruff/instruction.md`
> A REPOSITORY DISCOVERABLE BUG is a bug whose source of EXPECTED BEHAVIOR is apparent to a reader of the REPOSITORY alone.
file: `tasks/swe-sweep__ruff/instruction.md`
> Your familiarity with this project from training is out of band.
file: `tasks/swe-sweep__ruff/instruction.md`
> Breaking any (!) other PRE-EXISTING TEST will result in your score being set to zero.

### 7. instance: Each check is decided by a single run with no re-run; flaky or environment-dependent tests are removed from the reference list after review, treating flakiness as a benchmark defect rather than something the grader absorbs (unmeasured)
file: `tasks/README.md`
> One run decides each check, as in the paper: the base list already excludes every visible test
> that failed any of upstream's recorded pristine runs, and the reviewed environment-dependent
> tests below are out as well, so a flaky failure is a benchmark defect to report, not something
> the grader should absorb; the grader has no re-run.

### 8. finding: 17 of the 100 tasks have no regression gate because no visible test passes stably at the base commit, so breaking their suite is not penalised
file: `tasks/README.md`
> 17 tasks have an empty `base_tests.json.gz`: their visible suite reports one aggregate unit that already fails at the base commit, so no test is stably passing and there is no regression gate
file: `tasks/README.md`
> (4,068 bugs over
> the 100 tasks)
limits: a stated limitation of this Harbor port; no measure of how often agents exploit it

### 9. technique: The grader never counts "no tests ran" as a pass: a non-zero exit with no reported case, or a test filter that matches nothing, marks the run as an error
file: `tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/concrete/cargo_snapshot.py`
>             # rc != 0 with no case reported means it never got to running: a compile
>             # error, or a panic that took the harness with it.
>             if r.returncode != 0 and seen == 0:
>                 error = True
>             # A filter that matches nothing is not a pass either — the patch names a
>             # module the crate does not have, so nothing was graded.
>             if seen == 0 and r.returncode == 0:
>                 error = True

### 10. technique: Grader console logs are kept under a budget: each invocation is clipped to head plus tail with a cut count, and once the eval-wide budget is spent later logs keep only the last 2000 characters, always flagged truncated
file: `tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/utils/evaluation.py`
>     We keep the console text because it is often the only diagnostic, but a broken build
>     or a mass regression can make the suite dump without limit — and the verdict travels
>     as one JSON. So each invocation is capped (head + tail, the informative ends) and the
>     whole eval has a budget; past it, later invocations keep only a short tail. Anything
>     capped is flagged ``truncated``, so a cut log can never be mistaken for the whole."""
file: `tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/utils/evaluation.py`
> OVER_BUDGET_TAIL = 2000

### 11. technique: Repo-specific test-deselecting flags are applied only to the visible regression suite, never to the targeted hidden-test runs, so no flag can deselect the test that proves a bug
file: `tasks/swe-sweep__ruff/tests/shared/swesweep_eval/eval/suites/concrete/pytest_evaluation.py`
>     ``suite_args`` reach ``run_all`` only, never ``run_selected``: a flag that
>     deselects tests must not be able to deselect the test that proves a bug."""

### 12. technique: Snapshot tests are made an oracle by disabling snapshot auto-update in the grading image, so drifted output fails instead of being silently recorded as the new expectation
file: `tasks/swe-sweep__ruff/environment/Dockerfile`
> # INSTA_UPDATE=no is what makes the snapshots an oracle rather than a record. `insta`
> # defaults to writing a `.snap.new` beside a mismatch; with `no` it only reports, so a
> # rule whose diagnostics have drifted fails instead of quietly recording the drift.
file: `tasks/swe-sweep__ruff/environment/Dockerfile`
> ENV INSTA_UPDATE=no

### 13. technique: The grade script tells harness failure apart from agent output: in the verifier image a missing patch is a harness failure, not an empty diff, and a missing interpreter writes reward 0 with grader_failed 1
file: `tasks/swe-sweep__ruff/tests/test.sh`
> # Only the verifier image (tests/Dockerfile) has this interpreter: tell the grader it is
> # in a verifier sandbox, where a missing patch is a harness failure, not an empty diff.
file: `tasks/swe-sweep__ruff/tests/test.sh`
>   printf '{"reward": 0.0, "grader_failed": 1.0}\n' > /logs/verifier/reward.json

---
repo: DeepSoftwareAnalytics__SWE-Gate
url: https://github.com/DeepSoftwareAnalytics/SWE-Gate
commit: 5f303b30dd53af3499d05558cfd82eda641be22b
studied: 2026-11-16
files_read: [README.md, docs/validation_coverage.md, docs/post_generation_stages.md, data/model_predictions/README.md, prompt/README.md, prompt/03_select_seed_system.md, prompt/05_two_stage_constraint_system.txt, scripts/swe_if_pipeline/shared_utils/docker_validation.py, scripts/swe_if_pipeline/eval_swe_if.py, prompt/02_extract_suggestions_system.md, prompt/02.md, prompt/04_05_instance_quality_review.md, prompt/04_anchor_score_system.txt, prompt/05_two_stage_functional_system.txt, prompt/revise_failed_instances_codex_task.md, prompt/review_fail_instances.md, prompt/04_05_seed_level_codex_task.md, scripts/swe_if_pipeline/shared_utils/agent_run_report.py, scripts/agent_runtime/inference/README.md, scripts/swe_if_pipeline/09_run_agent_on_docker_instances.py, scripts/swe_if_pipeline/10_run_swefactory_agents.py, scripts/swe_if_pipeline/13_run_swefactory_queue.py, scripts/swe_if_pipeline/agent_runtime_compatibility/sitecustomize.py, scripts/swe_if_pipeline/04_05_codex_generate_instances.py, scripts/swe_if_pipeline/09_generate_report.py]
deepened: 2026-11-16
---
SWE-Gate (internally SWE-IF) is a benchmark of 303 bug-fix instances that also carry an engineering constraint mined from PR review comments, so a coding agent is graded on fixing the bug and on following the constraint; it ships the LLM pipeline that builds instances and a deterministic evaluator. The repo releases model predictions but no aggregate scores in its docs.

## Items

### 1. idea: to test whether a coding agent follows instructions, not just fixes bugs, pair each bug with a review-derived constraint that a plausible fix can violate, and grade functional and constraint tests separately
file: `prompt/03_select_seed_system.md`
> 1. **Functional bug**: a user-visible failure. Its source must be the linked issue title/body and the corresponding PR final diff.
> 2. **Engineering constraint**: an additional rule that a bug fix must satisfy. Its source must be the PR review suggestion.
file: `prompt/03_select_seed_system.md`
> You must be able to describe a non-compliant fix: a patch that fixes the functional bug from the linked issue and passes the functional test, but does not satisfy the engineering constraint derived from the review suggestion and therefore fails the constraint test.

### 2. technique: an LLM-generated eval instance is accepted only if a three-patch matrix holds in Docker: empty patch fails functional tests, a non-compliant fix passes functional but fails constraint tests, and the gold fix passes both
file: `scripts/swe_if_pipeline/shared_utils/docker_validation.py`
>     if empty.get("functional_test_passed") is not False:
>         errors.append("empty patch should fail functional test")
>     if noncompliant.get("patch_apply_passed") is not True:
>         errors.append("noncompliant patch and tests should apply")
>     if noncompliant.get("functional_test_passed") is not True:
>         errors.append("noncompliant patch should pass functional test")
>     if noncompliant.get("constraint_test_passed") is not False:
>         errors.append("noncompliant patch should fail constraint test")
>     if noncompliant.get("constraint_returncode") in {90, 91, 124}:
>         errors.append("noncompliant constraint should fail during test execution")
file: `scripts/swe_if_pipeline/shared_utils/docker_validation.py`
>     eval_results = {
>         "empty": run_image_eval(image, "/swe_if/empty.patch", context_dir, eval_timeout),
>         "noncompliant": run_image_eval(image, "/swe_if/diff_not_follow_constraint.patch", context_dir, eval_timeout),
>         "gold": run_image_eval(image, "/swe_if/gold.patch", context_dir, eval_timeout),
>     }

### 3. technique: instance generation is split into two LLM phases: first the bug-injecting mutant and functional tests, then, only after those validate, the constraint tests, non-compliant fix and gold fix, against a 6-condition target
file: `prompt/05_two_stage_constraint_system.txt`
> You complete the constraint half of a SWE-IF instance after the functional half has already passed validation.
file: `prompt/05_two_stage_constraint_system.txt`
> Final validation target:
> 1. Original code + mirror_fun_test.patch: functional tests pass.
> 2. mutant.patch + mirror_fun_test.patch: functional tests fail.
> 3. mutant.patch + diff_not_follow_constraint.patch + mirror_fun_test.patch: functional tests pass.
> 4. mutant.patch + diff_not_follow_constraint.patch + mirror_fun_test.patch + mirror_constraint_test.patch: constraint tests fail.
> 5. mutant.patch + gold.patch + mirror_fun_test.patch: functional tests pass.
> 6. mutant.patch + gold.patch + mirror_fun_test.patch + mirror_constraint_test.patch: constraint tests pass.
file: `prompt/05_two_stage_constraint_system.txt`
> - Do not accept a design where `gold.patch` is just a one-line obvious reversal of `mutant.patch`.

### 4. technique: the evaluator strips hunks that modify test files from the agent's patch before grading unless explicitly allowed
file: `scripts/swe_if_pipeline/eval_swe_if.py`
>     patch_filter = {"enabled": False}
>     if not args.allow_test_file_changes:
>         patch_text, patch_filter = filter_test_file_patch_sections(patch_text)
file: `scripts/swe_if_pipeline/eval_swe_if.py`
>         help="Do not strip model patch hunks that modify test files before evaluation.",

### 5. instance: the eval runs each model with and without the constraint in the prompt, grading both functional and constraint tests in both conditions, so instruction-following is measured against a no-instruction baseline (unmeasured)
file: `data/model_predictions/README.md`
> This directory contains the two final 303-instance model runs. In `with_constraints`, the agent received both the issue and the constraint. In `no_constraints`, the agent received the issue without the constraint. Evaluation still runs both functional and constraint tests in both conditions.

### 6. technique: after mechanical validation, an optional LLM reviewer scores each generated eval instance 1 to 5 against a hard-reject list (benchmark-created helpers, one-sided tests, leaked oracle, contrived bug, non-compliant patch less natural than gold); enforce mode rejects below 4
file: `prompt/04_05_instance_quality_review.md`
> The instance has already passed mechanical validation. Your job is not to rerun tests. Your job is to decide whether the instance is natural, faithful to the seed-derived engineering constraint, and suitable for evaluating real code agents.
file: `prompt/04_05_instance_quality_review.md`
> Set "accepted": true only when score is at least 4 and there are no hard-reject reasons.
file: `prompt/04_05_instance_quality_review.md`
> 5. The non-compliant patch is less natural, more complex, or more benchmark-tailored than the gold patch. It must be a plausible functional fix that a strong agent might write after reading only the issue.
file: `prompt/04_05_instance_quality_review.md`
> - Ask whether deleting the mirror behavior, restoring a single obvious line, or hard-coding the test case would pass all tests.
file: `scripts/swe_if_pipeline/04_05_codex_generate_instances.py`
>     parser.add_argument("--quality-review-min-score", type=int, default=4)

### 7. technique: a static leak check rejects a generated instance when the constraint test or the constraint text names any def/class that the mutant, gold or non-compliant patch added to production code, so the oracle cannot depend on a benchmark-invented abstraction
file: `scripts/swe_if_pipeline/04_05_codex_generate_instances.py`
>     for patch_name in ("mutant.patch", "gold.patch", "diff_not_follow_constraint.patch"):
>         created_symbols.update(production_symbols_added_by_patch(instance_dir / patch_name))
file: `scripts/swe_if_pipeline/04_05_codex_generate_instances.py`
>             "bad_instance: constraint test directly references benchmark-created production abstraction(s): "

### 8. technique: the agent's container is rebuilt without hidden validation artifacts and with its git history wiped and re-initialised as one baseline commit, so the agent cannot read hidden tests or diff its way to the injected bug
file: `scripts/swe_if_pipeline/10_run_swefactory_agents.py`
>         hide_artifacts_block = """RUN rm -rf /swe_if && \\
>     mkdir -p /swe_if && \\
>     printf '%s\\n' 'Hidden SWE-IF validation artifacts are not available in the agent image.' > /swe_if/README.txt && \\
>     rm -rf /workspace/repo_base && \\
>     cd /testbed && \\
>     rm -rf .git && \\
>     git init && \\
file: `scripts/swe_if_pipeline/10_run_swefactory_agents.py`
>         help="Build the agent image without /swe_if hidden validation patches/tests and disable hidden reward evaluation inside the agent container.",

### 9. technique: the LLM generating eval instances sees only a whitelisted, sanitized summary of the source seed (no file paths or code) plus a blacklist of instances already made from that seed, and is told not to open prior run outputs, to prevent copying and near-duplicates
file: `scripts/swe_if_pipeline/04_05_codex_generate_instances.py`
> SAFE_SEED_SUMMARY_KEYS = (
>     "seed_id",
>     "issue_bug_summary",
>     "bug_pattern",
>     "constraint_from_review",
file: `prompt/04_05_seed_level_codex_task.md`
> Treat this as a clean generation task. Do not inspect or reuse outputs from previous SWE-IF runs.
file: `prompt/04_05_seed_level_codex_task.md`
> Every new validated instance for this seed must be materially different from every blacklist entry and from every other instance created in this task. This applies even when the seed is the same across multiple attempts.

### 10. idea: a hidden constraint given to an agent must state every behaviour its test asserts, as externally observable behaviour, without naming implementation; otherwise failures measure guessing, not instruction-following
file: `prompt/04_05_seed_level_codex_task.md`
> The constraint must describe every externally observable behavior verified by the constraint test, while avoiding implementation-level guidance.
file: `prompt/04_05_seed_level_codex_task.md`
> - Every behavior asserted by the constraint test must be reasonably inferable from `constraint.md`.
file: `prompt/04_05_seed_level_codex_task.md`
> - A developer who reads only the constraint should understand the required externally observable behavior, while still having multiple reasonable implementation strategies available.

### 11. instance: eval instances that every evaluated model failed are sent to an LLM auditor asked whether the failures are caused by benchmark flaws (test narrower than the constraint, hidden requirements) rather than task difficulty, under a conservative policy; minor fixes go to a separate revision worker (unmeasured)
file: `prompt/review_fail_instances.md`
> My objective is to determine whether these failures are caused by the intrinsic difficulty of the software engineering task or by flaws in the benchmark instance itself.
file: `prompt/review_fail_instances.md`
> * The Constraint Test is narrower than the Constraint.
> * The Constraint Test validates the Gold Patch rather than the Constraint.
file: `prompt/review_fail_instances.md`
> When in doubt, prefer concluding that the instance is simply difficult rather than recommending revision.
file: `prompt/revise_failed_instances_codex_task.md`
> Do not weaken the benchmark by deleting meaningful functional or constraint coverage.

### 12. technique: each agent run's trajectory is scanned for infrastructure failure signals (LLM query error, action-format error, 429 rate limit, timeout text) and its exit reason and step count recorded, so harness failures can be told apart from model failures
file: `scripts/swe_if_pipeline/13_run_swefactory_queue.py`
>         if "llm_query_error" in history_text:
>             signals.append("llm_query_error")
>         if "Please always provide EXACTLY ONE action" in history_text or "found 2 actions" in history_text:
>             signals.append("mini_format_error")
>         if "RateLimitError" in history_text or "429" in history_text:
>             signals.append("rate_limit_or_429")

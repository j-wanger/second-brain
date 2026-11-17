---
repo: DeepSoftwareAnalytics__SWE-Gate
url: https://github.com/DeepSoftwareAnalytics/SWE-Gate
commit: 5f303b30dd53af3499d05558cfd82eda641be22b
studied: 2026-11-16
files_read: [README.md, docs/validation_coverage.md, docs/post_generation_stages.md, data/model_predictions/README.md, prompt/README.md, prompt/03_select_seed_system.md, prompt/05_two_stage_constraint_system.txt, scripts/swe_if_pipeline/shared_utils/docker_validation.py, scripts/swe_if_pipeline/eval_swe_if.py]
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

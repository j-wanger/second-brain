---
repo: SWE-bench__SWE-bench
url: https://github.com/SWE-bench/SWE-bench
commit: 02e7a74ffd0b707aab73d203fe87bdc7c76afc8e
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/blog/index.md, docs/guides/datasets.md, docs/guides/create_rag_datasets.md, docs/faq.md, swebench/collect/make_lite/README.md, swebench/harness/grading.py, swebench/harness/utils.py, swebench/harness/run_evaluation.py, swebench/harness/infra_failure.py, swebench/image_builder/docker_utils.py]
---
The SWE-bench benchmark and its Docker-based evaluation harness: given a repository and a GitHub issue, a model must produce a patch, graded by running the repo's fail-to-pass and pass-to-pass tests.

## Items

### 1. technique: Grading cross-checks parsed test logs against the test command's recorded exit code, so a patch that prints its own "PASSED" lines (e.g. via a conftest hook) while the run exits non-zero is not graded as passing.
file: `swebench/harness/grading.py`
>         # A patch can print its own "PASSED" lines (e.g. from a conftest.py hook),
>         # so cross-check the log against the test command's exit status, recorded
>         # by the eval script. Exiting non-zero while reporting no failure at all
>         # means the log is not describing the run that actually happened.
file: `swebench/harness/utils.py`
>     Eval scripts end with a `git checkout` that resets the test files, and run
>     under `set -uxo pipefail` without `-e`, so the script's exit status is the
>     reset's, not the tests'. Capturing `$?` immediately after the test command
>     and echoing it after the end marker keeps the value out of the parsed region.

### 2. technique: A run with no parsed results and no sign the test suite ran is rejected as invalid instead of counted as resolved, because fail-only grading would otherwise treat absent tests as passes.
file: `swebench/harness/grading.py`
>         if not status_map and not SUITE_RAN.search(content):
>             # No parsed results *and* no sign the suite ran: the run is invalid, not
>             # a pass. Under EvalType.FAIL_ONLY an absent test counts as success, so
>             # without this a suite that never started (e.g. a browser that fails to
>             # launch) scores every F2P test as resolved.
>             return {}, False

### 3. technique: Environment images are built "timesafe": clone at the base commit, remove the remote and tags newer than it, expire reflog, gc, and fail the build if any commit after the base timestamp remains, so the agent cannot read the future fix from git.
file: `swebench/image_builder/docker_utils.py`
>     Generate a list of shell commands to clone a Git repository and remove references to future information.
file: `swebench/image_builder/docker_utils.py`
>         "git remote remove origin",
>         f"TARGET_TIMESTAMP=$(git show -s --format=%ct {base_commit})",
file: `swebench/image_builder/docker_utils.py`
>         "git reflog expire --expire=now --all",
>         "git gc --prune=now --aggressive",
>         "AFTER_TIMESTAMP=$((TARGET_TIMESTAMP + 1))",
>         'COMMIT_COUNT=$(git log --oneline --all --after="@$AFTER_TIMESTAMP" | wc -l)',
>         '[ "$COMMIT_COUNT" -eq 0 ] || exit 1',
file: `CHANGELOG.md`
> * #471 Fix git log leakage in environment images

### 4. technique: "Resolved" requires every fail-to-pass test to pass and every pass-to-pass test to keep passing; partial fixes are reported separately, so fixing the issue while breaking other behaviour does not count.
file: `swebench/harness/grading.py`
>         - If fail-to-pass (Resolution) = 1 and pass-to-pass (Maintenance) = 1 -> FULL
>         - If (fail-to-pass (Resolution) < 1 and > 0) and pass-to-pass (Maintenance) = 1 -> PARTIAL
>         - Otherwise -> NO

### 5. technique: Infrastructure failures are classified post hoc from log signatures (environment vs ambiguous) and reported, but stay in the score denominator so a broken environment is visible without silently changing the result.
file: `swebench/harness/infra_failure.py`
> Separates "the environment broke" from "the model's patch was wrong" using
> signatures in logs the harness already writes, so a broken image is not silently
> counted as a model failure.
file: `swebench/harness/infra_failure.py`
> 2. It is advisory. A flagged instance stays in `unresolved_ids` / `error_ids`
>    exactly as before, so the scoring denominator is unchanged.

### 6. finding: 676 expected test ids in SWE-bench Verified are truncated mid-parameter, 47 of them ambiguous; grading works around this with prefix matching, which the authors flag as a misplaced data fix.
file: `swebench/harness/grading.py`
>     676 expected ids in SWE-bench_Verified are truncated mid-parameter (issue #290),
file: `swebench/harness/grading.py`
>     TODO(john-b-yang): wrong placement — a pytest/Verified-specific data defect
>     encoded in grading, which is meant to be benchmark-agnostic.
>     TODO(john-b-yang): relocate by repairing the 676 truncated ids in a Verified
>     revision (47 are ambiguous, needing manual resolution), then delete this.
limits: none stated (count from a code comment referencing issue #290; no method of counting given).

### 7. instance: Benchmark subsets for cheaper or more trustworthy evaluation: Lite (300 test instances) drops short, multi-file, multi-hunk and file-creating tasks; Verified is 500 problems engineers confirmed solvable. (unmeasured)
file: `swebench/collect/make_lite/README.md`
> SWE-bench lite consists of 300 test instances and 23 development instances; both subsets of the full SWE-bench splits. We filter the full SWE-bench according to the following criteria to get *lite*:
file: `swebench/collect/make_lite/README.md`
> - We remove instances that have fewer than 40 words in the problem statement.
> - We remove instances that edit more than 1 file.
> - We remove instances where the gold patch has more than 3 edit hunks (see [patch](https://man7.org/linux/man-pages/man1/patch.1.html)).
file: `README.md`
> * **[Aug. 13, 2024]**: Introducing *SWE-bench Verified*! Part 2 of our collaboration with [OpenAI Preparedness](https://openai.com/preparedness/). A subset of 500 problems that real software engineers have confirmed are solvable. Check out more in the [report](https://openai.com/index/introducing-swe-bench-verified/)!

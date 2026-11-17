---
repo: camunda__camunda
url: https://github.com/camunda/camunda
commit: 69a80c3fca4ce8b92d3f35b6591e9e40af93b6c7
studied: 2026-11-16
files_read: [docs/monorepo-docs/flaky-test-gate.md, .github/actions/detect-new-flaky-tests/README.md, .github/actions/detect-new-flaky-tests/detect_new_flaky_tests.py, .github/actions/detect-new-flaky-tests/action.yml, .github/actions/detect-new-flaky-tests/test_detect_new_flaky_tests.py]
---
A sparse checkout of the Camunda monorepo holding only its CI "flaky test gate": a GitHub Action that blocks PRs introducing new flaky tests. No agent code; it is relevant only as a verification gate that resists retry-until-green, a failure mode shared by automated (and agentic) fix loops.

## Items

### 1. finding: in a 6-day window, 4 of 4 flaky-test alerts that a retry-tolerant gate marked "resolved" had no code fix; all were retry luck
file: `docs/monorepo-docs/flaky-test-gate.md`
> Before sticky alerts, the bot resolved the comment whenever a subsequent CI run found no new flakes. That meant **any retry-luck pass silenced the alert** — authors could hit "Re-run jobs" until CI went green and merge with the latent flake still present. Empirical audit of the 6-day window after PR [#53683](https://github.com/camunda/camunda/pull/53683) showed that 4 out of 4 "resolved" alerts in that window had **no code fix** — they were all pure retry luck.
limits: n = 4 alerts over a 6-day window in one repository; no further method stated.

### 2. technique: a flagged failure clears only after the flagged method is modified (checked with git log -L) and then 3 subsequent runs pass with zero retries; any retry-pass resets the counter to 0
file: `.github/actions/detect-new-flaky-tests/detect_new_flaky_tests.py`
>         if entry["key"] in current_flake_keys:
>             entry["clean_runs_since_modified"] = 0
>             continue
>         if not entry.get("method_last_modified_sha"):
>             continue
file: `.github/actions/detect-new-flaky-tests/detect_new_flaky_tests.py`
> MIN_CLEAN_RUNS = 3
file: `docs/monorepo-docs/flaky-test-gate.md`
> 3. Each run sees the test pass on retry. Counter **stays at 0** — there's no modification, so the counter doesn't increment regardless of how many clean runs accumulate.

### 3. technique: gate state is stored as base64 JSON in a hidden HTML comment in the bot's PR comment, because run-scoped artifacts are deleted on "Re-run jobs" and silently reset the counter
file: `.github/actions/detect-new-flaky-tests/README.md`
> State was previously a per-PR workflow artifact (`flaky-gate-state-pr-<N>`,
> selected newest-by-`created_at`). The root cause: GitHub's "Re-run jobs"
> button starts a new run attempt and **deletes the run's own prior-attempt
> artifacts**, and `upload-artifact overwrite` is run-scoped.
file: `.github/actions/detect-new-flaky-tests/detect_new_flaky_tests.py`
>     The full state JSON is base64-encoded inside an HTML comment: invisible in
>     the rendered comment, but round-trips exactly on the next run.
Note: `docs/monorepo-docs/flaky-test-gate.md` still describes the older artifact store (`flaky-gate-state-pr-<PR_NUMBER>` with 30-day retention); the code and action README use the PR comment.

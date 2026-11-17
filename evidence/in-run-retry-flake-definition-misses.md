---
name: Defining a flake by in-run retries alone misses cross-run flakes
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A reporter that marks a test flaky only when the runner retried it inside one run does not count a test that fails in one run and passes in the next (confirmed by issue #253).

## Sources
- notes/items/gh-ctrf-io-github-test-reporter.md: isTestFlaky in run-insights.ts; the note infers a suite with no in-run retries would show zero flakes
- notes/items/arxiv-org-abs-2607-09345.md: artifact README: for Cypress, runner retry flags found 70 candidates and the cross-run same-commit rule 79, none overlapping; Playwright overlapped on 18 of 189
- notes/items/gh-mikepenz-action-junit-report.md: on a whole-run rerun the reporter sees only the latest attempt's results, so it cannot label flakes across attempts

## History
- 2026-11-16 b21: created from ctrf github-test-reporter
- 2026-11-16 b33: Sources line added from the flaky-detection limits paper
- 2026-11-16 b46: Sources line from action-junit-report

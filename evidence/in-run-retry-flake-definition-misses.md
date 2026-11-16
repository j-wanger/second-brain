---
name: Defining a flake by in-run retries alone misses cross-run flakes
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A reporter that marks a test flaky only when the runner retried it inside one run does not count a test that fails in one run and passes in the next (confirmed by issue #253).

## Sources
- notes/items/gh-ctrf-io-github-test-reporter.md: isTestFlaky in run-insights.ts; the note infers a suite with no in-run retries would show zero flakes

## History
- 2026-11-16 b21: created from ctrf github-test-reporter

---
name: Reuse a past pass only when everything it covered is unchanged
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Skip a test only when a passing run exists at a commit where its covered files and tracked files were identical to now; any change to a tracked file, such as a build file, forces every test.

## Sources
- notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md: Datadog Test Impact Analysis; the server holds past passes and returns the skippable suites
- notes/items/doi-org-10-1145-2771783-2771784.md: Ekstazi stores each test's touched files with checksums from a run and skips the test while every hash matches; no diff or old revision needed
- sources/repos/renovatebot__renovate.md: repo study: a stop hook skips its check while a SHA-256 of the base commit, changed files with contents and deleted files matches the last pass; a failed check stores no fingerprint

## History
- 2026-11-16 b35: created from the Datadog Test Impact Analysis docs
- 2026-11-16 b35: Sources line added from the Ekstazi paper
- 2026-11-18 b152: Sources line from the Renovate repo study

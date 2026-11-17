---
name: Most flaky-test reports give no way to reproduce the flake
kind: finding
attached_to:
  - {to: reproduce-flake-before-fixing, as: evidence+}
---
Of 235 fixed UI flaky-test reports from 62 projects, 141 gave no reproduction method; the rest named a platform, reordered or pruned the suite, reset configuration, or forced conditions such as a fake date or short timeouts.

## Sources
- notes/items/arxiv-org-abs-2103-02669.md: Table V; keyword-mined, closed and fixed reports from popular repos, a biased sample by the authors' threats section

## History
- 2026-11-17 b76: created from the UI flaky tests study

---
name: Sample eval tasks from commit history with a seeded order
kind: technique
attached_to:
  - {to: keep-eval-tasks-comparable-in-size, as: technique}
---
Sample eval tasks from git history: code excludes bulk (over 60 files) and trivial (under 15 lines) commits, a no-tool model labels the rest from subject and body only, and a seeded per-commit hash order fixes the sample.

## Sources
- sources/repos/perplexityai__SPACE.md: slop-score scripts/select_scenarios.py and assets/commit-triage-prompt.md; one label change moves at most one pick per stratum (unmeasured)

## History
- 2026-11-18 b148: created from the SPACE repo study

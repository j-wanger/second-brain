---
name: Sample eval tasks from commit history with a seeded order
kind: technique
attached_to:
  - {to: keep-eval-tasks-comparable-in-size, as: technique}
---
One source samples eval tasks from git history: bulk (over 60 files) and trivial (under 15 lines) commits are excluded, a no-tool model labels the rest from subject and body only, and a seeded order fixes the sample. State exclusions.

## Sources
- sources/repos/perplexityai__SPACE.md: slop-score scripts/select_scenarios.py and assets/commit-triage-prompt.md; one label change moves at most one pick per stratum (unmeasured)

## History
- 2026-11-18 b148: created from the SPACE repo study
- 2026-11-27 evaluation closeout: statement revised per evaluation/2 (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md; review/evaluation-2-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.

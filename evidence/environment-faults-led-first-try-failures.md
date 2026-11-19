---
name: Environment faults made up most first-try failures in app builds
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
  - {to: separate-environment-faults, as: evidence+}
---
In 90 agentic app-build runs, the Docker build failed first try in 44% of runs, and environment criteria (install, build and run, restart) made up 55% of all first-try failures.

## Sources
- notes/items/arxiv-org-abs-2607-02436.md: reasoning-effort study Table 3; one task

## History
- 2026-11-16 b51: created from the reasoning-effort study
- 2026-11-19 b169: also attached to separate-environment-faults (consolidation), kept on error-analysis-before-evaluators: rule 6 sibling of env-barriers-in-failures: environment faults made up most first-try failures, which this idea says to count apart; its failure-category use stays

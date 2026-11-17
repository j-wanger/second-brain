---
name: Environment faults made up most first-try failures in app builds
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
In 90 agentic app-build runs, the Docker build failed first try in 44% of runs, and environment criteria (install, build and run, restart) made up 55% of all first-try failures.

## Sources
- notes/items/arxiv-org-abs-2607-02436.md: reasoning-effort study Table 3; one task

## History
- 2026-11-16 b51: created from the reasoning-effort study

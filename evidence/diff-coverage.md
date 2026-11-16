---
name: Measure diff coverage, the share of changed lines any test runs
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For a change, join its added lines with a coverage report of the full suite at the change's head: each added line is covered, missed or not executable. Score files with no executable added lines as none, not 0.

## Sources
- notes/items/arxiv-org-abs-2607-18057.md: find-diff-coverage.py joins added file:line against Cobertura XML, matching paths by longest suffix; a passing suite says nothing if no test runs the changed lines

## History
- 2026-11-16 b13: created from the agentic PR coverage study

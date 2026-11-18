---
name: Measure diff coverage, the share of changed lines any test runs
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For a change, join its added lines with a coverage report of the full suite at the change's head: each added line is covered, missed or not executable. Score files with no executable added lines as none, not 0.

## Sources
- notes/items/arxiv-org-abs-2607-18057.md: find-diff-coverage.py joins added file:line against Cobertura XML, matching paths by longest suffix; a passing suite says nothing if no test runs the changed lines
- sources/repos/SageSELab__Agentic-Pull-Request-Test-Coverage.md: reverse-test-patch.py keeps only test-file chunks, so coverage runs with and without the agent's tests give diff coverage before and after
- sources/repos/logic-star-ai__swt-bench.md: SWT-Bench coverage delta: executable lines changed by the gold patch that the generated tests newly cover beyond the base suite, traced only over changed files

## History
- 2026-11-16 b13: created from the agentic PR coverage study
- 2026-11-17 b104: Sources line from the agentic PR coverage repo study
- 2026-11-18 b139: Sources line from the SWT-Bench repo study

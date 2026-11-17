---
name: A minimal-change clause made the agent skip the requirements file
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
A clause to start from the failing test, make the smallest change and stop once criteria pass was free on clear tasks; on an ambiguous spec it caused 3/5 hidden-test failures against 0/5: the agent skipped the requirements file.

## Sources
- notes/items/arxiv-org-abs-2608-01347.md: Appendix M; five runs per arm, one ambiguous task

## History
- 2026-11-16 b59: created from the prompt-induced waste benchmark

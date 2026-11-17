---
name: One harness cost 5-30x another per success at similar success
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
With the models fixed, one coding harness sent a 12-15x larger fixed prefix than another, took 2-7x more turns and cost 5-30x more per success at similar success; about half its calls were test runs, against 22%.

## Sources
- notes/items/arxiv-org-abs-2608-01347.md: Claude Code against pi, Section 6; small tasks, effect sizes may not transfer

## History
- 2026-11-16 b59: created from the prompt-induced waste benchmark

---
name: One-switch ablation kept caching and scoped notes
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Dropping one switch at a time from a minimal harness, against a 7.5-point noise floor, kept prompt caching (2.71 times the cost without it) and scoped notes, and cut high effort and tool search as cheaper without visible loss.

## Sources
- sources/repos/garrytan__g-harness-evals.md: docs/benchmarks/2026-10-31-harness-zero-select; dev, 20 public tasks read by the harness author; prompt layers tested only as a bundle

## History
- 2026-11-17 b126: created from the g-harness-evals repo study

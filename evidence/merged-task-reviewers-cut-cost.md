---
name: One reviewer with two verdicts beat two per-task reviewers in single runs
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Merging per-task spec and quality reviewers into one reviewer (one diff reading, two verdicts) took one project's run to 47.5 min, 15.7M tokens and $13.55, blind-judged 9/10 against baseline 7/10, in single runs per configuration.

## Sources
- sources/repos/obra__superpowers.md: docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md; a later same-config re-run showed large variance (same-config-rerun-range)

## History
- 2026-11-18 b145: created from the superpowers repo study

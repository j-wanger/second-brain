---
name: Merged reviewers plus focused tests beat baseline in single runs
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
On one project, iteration 2 merged per-task spec and quality reviewers into one and had implementers run the focused test while iterating, the full suite once; the run took 47.5 min, 15.7M tokens and $13.55, blind-judged 9/10 against baseline 7/10.

## Sources
- sources/repos/obra__superpowers.md: docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md; iteration 2 sits on top of iteration 1's changes, so the merge's own effect is not isolated; single runs per configuration; a later same-config re-run showed large variance (same-config-rerun-range)

## History
- 2026-11-18 b145: created from the superpowers repo study
- 2026-11-18 f-b145: statement now credits the result to iteration 2's bundle (reviewer merge plus focused-test change, on top of iteration 1), not to the merge alone (verifier b145, log 19531)

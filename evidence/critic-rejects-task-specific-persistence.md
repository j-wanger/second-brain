---
name: A critic rejects harness edits that could persist task-specific data
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Before any evaluation, a model critic reviews each harness diff after the denylist, rejecting task leakage, no-ops, grader gaming, undeclared bundling, unbounded loops and memory or skill code that can persist task-specific data across trials; an unparseable verdict rejects.

## Sources
- sources/repos/google-research__rrsi.md: rrsi/critic.py; rejects after 3 unparseable attempts; no rejection rate reported; unmeasured

## History
- 2026-11-17 b129: created from the RRSI repo study

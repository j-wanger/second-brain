---
name: A review finding without its evidence fields cannot block
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Reviewer findings fill an evidence schema (invariant, entry point, base and head behaviour, reproducer, ownership); code downgrades any blocking-severity finding missing a field, or repeating an earlier finding's invariant, to a non-blocking hypothesis.

## Sources
- sources/repos/NVIDIA__OpenShell.md: gator-gate review-findings schema and validate-review-findings; only validated entries may block or become inline comments; unmeasured

## History
- 2026-11-17 b100: created from the OpenShell repo study

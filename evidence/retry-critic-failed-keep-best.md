---
name: Rerun only critic-failed instances and keep the best attempt
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
Rerun only instances a cheap critic, such as finished with a non-empty patch, marks failed, raise temperature from 0.0 to 0.1 on retries, and keep each instance's best attempt ranked critic success, then non-error, then error.

## Sources
- sources/repos/OpenHands__benchmarks.md: benchmarks/utils iterative evaluation; the critic sees no hidden tests; unmeasured

## History
- 2026-11-17 b100: created from the OpenHands benchmarks repo study

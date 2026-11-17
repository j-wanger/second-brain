---
name: Execution-based and execution-free verifiers combined beat either alone, by the authors' report
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
The authors report that execution-based and execution-free verifiers each gave test-time gains with complementary weaknesses, and that combining them in best-of-N selection reached 51% pass@1 on SWE-Bench Verified.

## Sources
- sources/repos/R2E-Gym__R2E-Gym.md: README claim; per-verifier numbers, rollout counts and seeds are not restated there

## History
- 2026-11-17 b103: created from the R2E-Gym repo study

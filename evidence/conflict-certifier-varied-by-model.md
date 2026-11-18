---
name: "A split conflict certifier's detection varied by model"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Across four models on 349 SWE-bench tasks with a contradicting test, a split spec-and-test conflict certifier detected 0.570 to 0.728 of conflicts and missed 0.043 to 0.086; on clean originals it falsely flagged 0.034 to 0.120.

## Sources
- sources/repos/prmbiy__specguard.md: RESULTS.md oneoff table; one run per model except one model's mean of three; mutated test suites only; raw logs not in the repo

## History
- 2026-11-18 b149: created from the SpecGuard repo study

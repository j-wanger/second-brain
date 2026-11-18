---
name: Flag tests that kill most mutants as dominant
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Flag a test function whose kills reach more than 0.5 of all mutants as dominant, so one crash-like test cannot carry a suite's mutation score; such tests can be pruned to a skip list.

## Sources
- sources/repos/eth-sri__testsuitebench.md: mutation_safeguards.py DOMINANT_MUTANT_KILL_FRACTION = 0.5; pruning needs the --prune-failing-tests flag

## History
- 2026-11-17 b124: created from the TestSuiteBench repo study

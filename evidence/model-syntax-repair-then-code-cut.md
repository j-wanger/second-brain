---
name: Repair syntax with a few model re-prompts, then cut by code
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
While a generated test fails to parse, re-prompt the model to fix it up to 3 times; if it still fails, cut the output deterministically at the reported error line.

## Sources
- sources/repos/ExpertiseModel__MuTAP.md: generate_test_oracle.py, check_test_oracle_synx with a budget of 3 and synxtaxfixer as fallback; unmeasured in the repo

## History
- 2026-11-17 b93: created from the MuTAP repo study

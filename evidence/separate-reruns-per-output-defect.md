---
name: Resample an empty or assertion-less completion, each on its own budget
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Resample a completion that is empty, or that contains no assert, with a separate budget of 2 reruns for each condition, at temperature 0.8.

## Sources
- sources/repos/ExpertiseModel__MuTAP.md: generate_test_oracle.py, reruns_if_empty and reruns_no_assert; unmeasured in the repo

## History
- 2026-11-17 b93: created from the MuTAP repo study

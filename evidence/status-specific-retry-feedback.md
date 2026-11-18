---
name: Feed each retry the feedback its last attempt's status calls for
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Classify each attempt by running it, then send the next turn feedback for that status: up to 3 failing inputs with expected and actual output, or a prompt to try a qualitatively different strategy. Keep the best-ranked attempt.

## Sources
- sources/repos/codingWhale13__test-aware-mutants.md: the multi-turn mutant generator; results are not in the repo (unmeasured)

## History
- 2026-11-17 b119: created from the test-aware-mutants repo study

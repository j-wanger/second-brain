---
name: Fail an agent's pull request when a mutant in its changed code survives
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run mutation testing in CI on the pull request's changed code only, and fail the pull request when any mutant there survives, so a coding agent must add tests that catch changes to the code it wrote.

## Sources
- sources/repos/kaihowl__git-perf.md: .github/workflows/pr-mutation-testing.yml runs cargo-mutants --in-diff in strict mode; AGENTS.md tells agents to check for missed mutants before opening a pull request (unmeasured)

## History
- 2026-11-17 b134: created from the git-perf repo study

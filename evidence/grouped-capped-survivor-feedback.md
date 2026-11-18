---
name: Feed back surviving mutants grouped, capped and flagged as truncated
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Before mutation results reach the test-writing model, keep only surviving or uncovered mutants, cap them (20 by default), group them by behaviour category with at most 3 examples each, and add a truncated flag and a repair instruction.

## Sources
- sources/repos/rabbit0v0__Beyond-Coverage-and-Mutation-A-Blind-Spot-Analysis-of-LLM-Generated-Unit-Tests.md: scripts/run_java_sota_pipelines.py (unmeasured)

## History
- 2026-11-18 b151: created from the Beyond Coverage and Mutation repo study

---
name: Write the list of intended tests before any test code
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
  - {to: plan-tests-before-test-code, as: technique}
---
Before writing test code, have the model write a JSON list of intended tests, each with a category (normal, boundary, exception, branch, state), inputs, expected value and rationale.

## Sources
- notes/items/arxiv-org-abs-2610-32548.md: prompts/java_intention_planning_plan.txt

## History
- 2026-11-16 b56: created from ObligBench
- 2026-11-16 f-b56: also attached to the new plan-tests-before-test-code (verifier b56, log 8629)
- 2026-11-18 b151: Sources line from the Beyond Coverage and Mutation repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20205): the ObligBench paper note (notes/items/arxiv-org-abs-2610-32548.md), whose code is this repository, already cites prompts/java_intention_planning_plan.txt; rabbit0v0__Beyond-Coverage-and-Mutation-A-Blind-Spot-Analysis-of-LLM-Generated-Unit-Tests line removed; statement unchanged

---
name: On twelve custom Python methods, a scenarios-first chain-of-thought test prompt scored best but not significantly above simple prompting
kind: finding
attached_to:
  - {to: plan-tests-before-test-code, as: mixed}
---
A three-message prompt (reasoning steps, test-scenario analysis, then test code) gave the best results, up to 96.3% branch coverage and 57% average mutation score, but aggregated differences from simple prompting were statistically negligible.

## Sources
- sources/web/arxiv-2507-14256.md: twelve author-written Python methods, several models; the comparison credits the whole chain-of-thought sequence (reasoning steps and scenario analysis), not the scenario list alone; the authors note all models consistently missed critical testing scenarios and the dataset is small

## History
- 2026-11-24 b184: created; mixed on plan-tests-before-test-code: numerically best, but no significant gain in bugs caught (mutation score); statement reworded from "is unmeasured" to "is unclear"

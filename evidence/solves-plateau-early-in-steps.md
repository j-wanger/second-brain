---
name: Agent solves plateaued early while failing runs kept spending steps
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: size-the-step-cap, as: evidence+}
---
Under a $3 and 250-step budget, GPT-5 models showed strongly diminishing returns after 30 steps while Sonnet 4 maxed out around 100, so the step limit mostly sets cost: agents succeed fast and fail slowly.

## Sources
- sources/repos/OpenAgentEval__SWE-ABS.md: vendored SWE-bench GPT-5 post; mini-swe-agent bash-only; curves read from charts, counting no solve before submit

## History
- 2026-11-17 b100: created from the SWE-ABS repo study
- 2026-11-19 b168: attached to size-the-step-cap as evidence+ (promotion pass): successes plateaued at a model-specific step count, so a higher cap mostly bought cost

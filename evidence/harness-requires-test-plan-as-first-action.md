---
name: The harness can require the test plan as the agent's first action
kind: technique
attached_to:
  - {to: plan-tests-before-test-code, as: technique}
---
As an optional harness setting, the test-writing agent's first action must be one structured plan call naming the trigger input and expected output; the harness blocks any bash call or test write before it is recorded.

## Sources
- sources/repos/MSR-Orchard__execcritic.md: gentest.yaml prompt and generated_test_submit.py (require_grounding_plan, off by default; require_grounding_plan_first); read, not run

## History
- 2026-11-24 b182: created from the ExecCritic repo study, item 10

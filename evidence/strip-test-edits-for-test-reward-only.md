---
name: "Strip the agent's test-file edits for the test reward only"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before running hidden tests on a refactoring, strip the agent's edits to known test files so it cannot change its checker, but grade rubrics on the full diff, since some languages keep tests inline in source modules.

## Sources
- sources/repos/scaleapi__SWE-Atlas.md: SWE Atlas rf evaluate_rubrics.py and test.sh; unmeasured

## History
- 2026-11-18 b154: created from the SWE Atlas repo study

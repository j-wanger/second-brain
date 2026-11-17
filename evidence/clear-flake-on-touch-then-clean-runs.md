---
name: Clear a flake entry only after its code changed and clean runs follow
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Keep a flaky-test entry active until a commit touches the test method and 3 clean runs (observed, passed without retry) follow in the same job; any flake resets the count, and a cleared entry that flakes again turns active.

## Sources
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: detect_new_flaky_tests.py (MIN_CLEAN_RUNS = 3, git log -L on the method)

## History
- 2026-11-16 b65: created from Camunda's flaky test gate

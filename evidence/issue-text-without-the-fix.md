---
name: Write a planted bug's issue text without the fix or the tests
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Have a model write a planted bug's issue from the bug patch, failing test output and test source, in the style of real issue examples, forbidding it to give the fix, say tests failed or suggest test commands.

## Sources
- sources/repos/SWE-bench__SWE-smith.md: configs/issue_gen/ig_v2.yaml

## History
- 2026-11-17 b104: created from the SWE-smith repo study

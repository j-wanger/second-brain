---
name: Acceptance tests as git-excluded files with a clean-copy runner
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Give the agent its acceptance tests as git-excluded untracked files, plus a helper that runs them on its current changes in a clean copy, so it can check its work and the tests never enter its patch.

## Sources
- sources/repos/rm206__ParallACT_data_and_code.md: workspace.py provision_untracked and the ./run-tests prompt; unmeasured

## History
- 2026-11-18 b153: created from the ParallACT repo study

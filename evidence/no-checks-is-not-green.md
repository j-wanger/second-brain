---
name: No reported checks is not green
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
In a merge gate, treat zero reported checks as not green and a missing required check as not passed, so a pull request cannot merge before its checks were ever scheduled.

## Sources
- sources/repos/common-pattern__claudeflow.md: internal/tick/ci.go and internal/forge/forge.go; unmeasured

## History
- 2026-11-17 b120: created from the claudeflow repo study

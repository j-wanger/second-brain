---
name: The agent leaves changes uncommitted; the workflow does every external write
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
The implementing agent leaves its changes uncommitted and returns a result; the workflow commits, pushes and opens the pull request itself, so it can recheck the issue just before each write.

## Sources
- sources/repos/ccusage__ccusage.md: contribution-gate prompts/issue-implementation.md (unmeasured)

## History
- 2026-11-17 b118: created from the ccusage repo

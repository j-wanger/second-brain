---
name: A failing run with no parsed failures stays red
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When deciding a test run's exit code from parsed results, keep the failing code if the command failed with no parsed failures or any non-test error occurred; a missing or unparseable result is a failure, never a pass.

## Sources
- notes/items/gh-rwx-research-captain.md: run.go exit-code rules

## History
- 2026-11-16 b38: created from Captain

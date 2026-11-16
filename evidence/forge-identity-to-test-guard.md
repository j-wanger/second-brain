---
name: Test a guard by forging the state it checks
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Test an identity guard on one real child process by overwriting its stored identity, and assert that every killer and setter raises, rather than waiting for the rare real event such as pid reuse.

## Sources
- notes/items/gh-giampaolo-psutil.md: TestProcessPidReuse; empty start times use a mock

## History
- 2026-11-16 b36: created from psutil

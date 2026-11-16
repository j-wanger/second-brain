---
name: Test a guard by forging the state it checks
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Test an identity guard on one real child process by overwriting its stored identity, and assert that every killer and setter raises, rather than waiting for the rare real event such as pid reuse.

## Sources
- notes/items/gh-giampaolo-psutil.md: TestProcessPidReuse; empty start times use a mock

## History
- 2026-11-16 b36: created from psutil
- 2026-11-16 f-b36: moved from guard-fails-closed to measure-checker-on-a-panel (verifier b36, log 4947): forging identity is a wrong candidate the guard must reject, not the guard's behaviour when it cannot read or compute

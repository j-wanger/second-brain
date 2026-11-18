---
name: A gate asking for a reason from a fixed list passed almost every call
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
A gate requiring each one-task sub-agent spawn to give a reason from a closed list of five allowed 33 of 34 such calls in two days; it checked a reason's shape, not its truth, and was removed.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-solo-spawn-gate.md; two-day local audit, one host; the authors say the list read as a menu

## History
- 2026-11-18 b135: created from the KiroCrew repo study; a text reason did not restrain the action

---
name: "State changes through file edits bypassed a command gate"
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
In a gate stress test, 36.8% of state changes went through file Edit/Write on in-project state files, which the command classifier never evaluates; when the expected CLI was missing, the agent edited the state file directly.

## Sources
- notes/items/arxiv-org-abs-2604-04978.md: fake DevOps CLIs over a JSON state file; one model

## History
- 2026-11-16 b42: created from the permission-gate stress test

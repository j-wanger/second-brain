---
merged_into: bind-check-to-hash
name: The approver must see exactly what will run
aliases: []
kind: principle
parent: guard-the-boundary-out-of-reach
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations: []
---
Applied to approving a tool call: the approver must see exactly what will run. Execute what is rebuilt from the approved form, and reject values that do not survive that round trip unchanged.

## Implementations

## History
- 2026-11-17 b107: created from the Inspect repo study; guard-the-boundary-out-of-reach says where a check runs, not that it must see the exact action
- 2026-11-17 f-b107: merged into bind-check-to-hash (verifier b107, log 15355): that idea already states that a check or approval holds only for exactly what it saw and holds approval instances; the Inspect line and aliases moved there

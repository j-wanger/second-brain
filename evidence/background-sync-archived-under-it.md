---
name: A spec sync left to a background task was cut off while the summary said synced
kind: finding
attached_to:
  - {to: no-silent-failure, as: evidence+}
---
A skill that handed spec sync to a background task and archived the change at once moved the specs out from under the sync: specs were never updated, yet the summary reported synced. Sync now runs inline, checked first.

## Sources
- sources/repos/Fission-AI__OpenSpec.md: CHANGELOG; one reported failure, no count of affected runs (the case to avoid)

## History
- 2026-11-23 b180: created from the OpenSpec repo study (removal lens, note item 24)

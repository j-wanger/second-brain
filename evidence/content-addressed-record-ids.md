---
name: Content-addressed record ids let ledgers merge by union
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Give each run record an id derived from its content, so ledgers written separately, such as on two machines, merge by plain set union without conflicts or id collisions.

## Sources
- notes/items/radicle-xyz-guides-protocol.md: proposed from Radicle's content-addressed objects; inferred, no ledger conflict on record

## History
- 2026-11-16 b40: created from Radicle's protocol guide

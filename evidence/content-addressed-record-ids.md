---
name: Content-addressed record ids let ledgers merge by union
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Give each run record an id derived from its content, so ledgers written separately, such as on two machines, merge by plain set union without conflicts or id collisions.

## Sources
- notes/items/radicle-xyz-guides-protocol.md: proposed from Radicle's content-addressed objects; inferred, no ledger conflict on record
- notes/items/gh-gastownhall-beads.md: Beads issue IDs are a SHA-256 of title, description, creator, time and a nonce, with no central counter, so branches do not collide (unmeasured)
- sources/repos/gastownhall__beads.md: hash task ids let concurrent agents and branches create tasks without coordination; id length grows when the birthday-bound collision probability passes 25% (unmeasured)

## History
- 2026-11-16 b40: created from Radicle's protocol guide
- 2026-11-17 b72: Sources line from Beads
- 2026-11-17 b127: Sources line from the beads repo study; statement unchanged

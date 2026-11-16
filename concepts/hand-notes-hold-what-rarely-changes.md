---
name: Hand-written notes hold only what rarely changes
aliases: [codemap, ARCHITECTURE.md, invariants as absences]
kind: principle
parent: note-what-the-record-lacks
hubs:
  - {hub: derived-memory-drifts, role: primary}
relations:
  - {to: propagate-invalidation, type: supports, why: fast-changing detail left in a hand note goes stale unless tied to its source (via hash-bound-doc)}
---
A hand-written note over a changing record keeps only what changes rarely: the coarse map, boundaries and invariants, often stated as absences. Fast-changing detail is generated from the record or checked against it.

## Implementations
- notes/items/matklad-github-io-2021-02-06-architecture-md-html.md: ARCHITECTURE.md names coarse modules without linking them, calls out invariants such as "the model layer does not depend on the views", and is revisited a few times a year; rust-analyzer's version saw 1 to 5 edits a year

## History
- 2026-11-16 b5: created from matklad's ARCHITECTURE.md as a child of note-what-the-record-lacks; adds rate of change as the test for what a hand note may hold

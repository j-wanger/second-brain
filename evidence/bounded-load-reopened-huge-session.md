---
name: Paginated, capped loading reopened a session record that crashed its reader
kind: finding
attached_to:
  - {to: bound-durable-records, as: evidence+}
---
A 2.74 GB agent session record crashed a client reopening it. Loading it by turn pages with per-item caps reopened the 280-turn, 20,534-item session in about 5.1 s; turn pagination alone did not bound response size.

## Sources
- sources/repos/K9i-0__ccpocket.md: docs/codex-large-history.md; one affected session, checked against one CLI version; the caps are a display budget, not a byte or memory guarantee

## History
- 2026-11-17 b97: created from the ccpocket repo study

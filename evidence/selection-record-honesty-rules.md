---
name: No record means run; a partial run only extends a record
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
In a recorded-dependency test selector, a test with no record always runs, and a partial run (a name filter, a focused test) may only extend an existing record, never create one.

## Sources
- notes/items/vitest-dev-config-experimental.md: node/recorded-modules.ts and node/cache/dependencies.ts in Vitest

## History
- 2026-11-16 b40: created from the Vitest experimental config docs

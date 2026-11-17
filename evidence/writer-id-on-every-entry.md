---
name: "Tag every record with its writer and attempt"
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Tag every journal or ledger entry with its writer id and anchor, so a reader can tell a rerun in another process from the first run instead of one overwriting the other.

## Sources
- notes/items/gh-vercel-labs-durable-harness.md: the by and anchor fields on each entry; the note proposes writer id plus attempt on every ledger row

## History
- 2026-11-17 b69: created from vercel-labs/durable-harness

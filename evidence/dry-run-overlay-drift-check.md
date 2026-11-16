---
name: Detect drift by dry-running the generator on an overlay
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Run each generator against an in-memory overlay that records its writes and drops any write whose bytes equal the file on disk; any remaining change means the derived files are out of sync.

## Sources
- notes/items/nx-dev-docs-concepts-sync-generators.md: Nx FsTree and sync generators; the docs and code disagree on whether CI task runs enforce it

## History
- 2026-11-16 b39: created from the Nx sync generators docs

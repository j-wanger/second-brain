---
name: Build an index only when a configured consumer declares it
kind: technique
attached_to:
  - {to: precompute-before-the-question, as: technique}
---
Have each consumer declare which index types it depends on, and build only those, so no index is built unless a configured consumer names it.

## Sources
- notes/items/docs-continue-dev-reference-deprecated-codebase.md: core/indexing/CodebaseIndexer.ts builds only the index types loaded providers declare in dependsOnIndexing

## History
- 2026-11-16 b59: created from Continue's deprecated @Codebase page

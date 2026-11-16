---
name: A doc stores the hash of the source it describes
aliases: [doc freshness hash]
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
A derived doc records a hash of the source file it describes; a check fails, or asks for a rebuild, whenever the source changes and the doc does not.

## Sources
- notes/items/matklad-github-io-2021-02-06-architecture-md-html.md: rust-analyzer's lsp-extensions.md stores a hash of ext.rs and its tidy check fails when that file changes without the doc
- notes/items/gh-coldteadotai-abide.md: Abide hashes its rule sources and asks for a recompile of the rubric on a changed hash

## History
- 2026-11-16 b5: created from matklad's ARCHITECTURE.md (rust-analyzer); Abide added as a second instance

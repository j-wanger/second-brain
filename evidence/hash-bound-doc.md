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
- notes/items/gh-kensuh-open-agent-harness.md: an uncommitted per-worktree impact map binds HEAD, index digest, dirty bytes, config and the tool's own source digest; a stale map is refreshed or refused (incremental refresh claimed, not shown, byte-equal to a full build)
- notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md: Rust builds its CI matrix from one declarative file at run time, never committed, and keys caches by a hash of their inputs (analogy, not cost evidence)

## History
- 2026-11-16 b5: created from matklad's ARCHITECTURE.md (rust-analyzer); Abide added as a second instance
- 2026-11-16 b9: Sources line from open-agent-harness; statement unchanged
- 2026-11-16 b9: Sources line from the rustc-dev-guide CI page; statement unchanged

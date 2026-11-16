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
- notes/items/arxiv-org-abs-2610-07757.md: RepoNorm delivers its rule folder with a manifest pinning the snapshot commit and each file's sha256; the note proposes a reader that refuses a mismatched stamp
- notes/items/gh-resharma-contextcov.md: cli.py refuses a mapping whose source hash changed

## History
- 2026-11-16 b5: created from matklad's ARCHITECTURE.md (rust-analyzer); Abide added as a second instance
- 2026-11-16 b9: Sources line from open-agent-harness; statement unchanged
- 2026-11-16 b9: Sources line from the rustc-dev-guide CI page; statement unchanged
- 2026-11-16 f-b9: rustc-dev-guide Sources line removed (verifier b9: a CI matrix built at run time and never committed does not record its source's hash; shared topic only); statement unchanged
- 2026-11-16 b33: Sources line added from RepoNorm
- 2026-11-16 b41: Sources line from the ContextCov repo

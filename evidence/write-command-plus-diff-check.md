---
name: One command writes generated files; a check that never writes diffs each
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Split committed generated files into one update command that rewrites them all and a check that never writes: one byte diff per file, whose failure names the file and the exact command that fixes it.

## Sources
- notes/items/blog-aspect-build-bazel-can-write-to-the-source-folder.md: bazel-lib write_source_files; umbrella update chains every updater; a missing file fails as a test, not at analysis, so the update still runs; watchers must ignore outputs and formatters skip them; byte equality breaks on line endings
- notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md: protobuf's staleness_test: one binary per output checks or fixes, and check mode prints the exact --fix command
- notes/items/matklad-github-io-2022-03-26-self-modifying-code-html.md: rust-analyzer moved generation out of tests so a doc fix need not build the workspace; codegen now writes or fails, never both, and CI runs the check-only mode
- notes/items/nx-dev-docs-concepts-sync-generators.md: nx sync:check exits 1 with each generator's message, per-item details and one fix command, so a non-interactive agent can act without reading the script

## History
- 2026-11-16 b34: created from the Bazel source-folder post
- 2026-11-16 b38: Sources line from protobuf's post-merge regeneration script
- 2026-11-16 b39: Sources line added from matklad's self-modifying code post
- 2026-11-16 b39: Sources line added from the Nx sync generators docs

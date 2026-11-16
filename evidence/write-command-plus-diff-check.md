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

## History
- 2026-11-16 b34: created from the Bazel source-folder post
- 2026-11-16 b38: Sources line from protobuf's post-merge regeneration script

---
name: Check a model-passed read path against the root before and after resolving symlinks
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before a file tool reads a path the model passed, join it to the repository root and check it stays inside; resolve symlinks and check again, refusing any path outside.

## Sources
- sources/repos/alibaba__open-code-review.md: filereader.go and the assurance case's path-traversal row; read side only; unmeasured
- sources/repos/yamadashy__repomix.md: src/mcp/pathScope.ts rejects absolute paths, ~ home refs and any .. segment, then catches symlink escapes via realpath (unmeasured)

## History
- 2026-11-17 f-b112: created (verifier b112, log 15856): moved from contain-file-tool-paths-by-realpath, whose statement also prescribes per-ancestor checks and atomic writes this source does not show
- 2026-11-18 b164: Sources line from the Repomix repo study

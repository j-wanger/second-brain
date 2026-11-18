---
name: Contain an agent's file tool by resolving paths and every ancestor
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
For agent-requested file operations, check the resolved path stays under the root, then realpath each existing ancestor to block symlink escapes, and write via temp file plus rename. A rename destination-exists check stays best effort: POSIX rename overwrites silently.

## Sources
- notes/items/docs-claude-com-en-docs-agents-and-tools-tool-use-memory-tool.md: reference memory backend in the TypeScript SDK (validateNoSymlinkEscape, atomicWriteFile)

## History
- 2026-11-17 b74: created from the Claude memory tool docs
- 2026-11-17 b112: Sources line from the open-code-review repo study
- 2026-11-17 f-b112: open-code-review Sources line removed (verifier b112, log 15856): a read-side containment check alone does not support a statement that also prescribes per-ancestor realpath checks and temp-file-plus-rename writes; stored as its own technique, check-read-paths-against-root-around-symlinks

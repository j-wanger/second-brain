---
name: Contain an agent's file tool by resolving paths and every ancestor
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
For agent-requested file operations, check the resolved path stays under the root, then realpath each existing ancestor to block symlink escapes, and write via temp file plus rename. A rename destination-exists check stays best effort: POSIX rename overwrites silently.

## Sources
- notes/items/docs-claude-com-en-docs-agents-and-tools-tool-use-memory-tool.md: reference memory backend in the TypeScript SDK (validateNoSymlinkEscape, atomicWriteFile)
- sources/repos/alibaba__open-code-review.md: file reader checks model-passed paths against the repository root before and after symlink resolution; read side only, no write path

## History
- 2026-11-17 b74: created from the Claude memory tool docs
- 2026-11-17 b112: Sources line from the open-code-review repo study

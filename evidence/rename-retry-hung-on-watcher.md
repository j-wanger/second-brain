---
name: A rename retry hung deletes while a watcher held the folder
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
In one editor, a retry on the rename-aside step made deletes hang while a file watcher held the folder, so the retry was removed from that path and a failed rename falls back to an in-place delete.

## Sources
- notes/items/gh-microsoft-vscode-blob-main-src-vs-base-node-pfs-ts.md: a comment removed in VS Code commit 00f0f260b, issue 139908; renameWithRetry nearby still retries with a 60 s budget

## History
- 2026-11-17 b77: created from VS Code's pfs.rimraf note

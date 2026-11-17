---
name: A swallowed job-assignment failure silently drops kill-on-parent-death
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Read in code: when assigning a child to its kill-on-close job fails with access denied under an outer job that cannot nest (before Windows 8), libuv swallows the error, so that child silently loses kill-on-parent-death.

## Sources
- notes/items/gh-libuv-libuv-blob-v1-x-src-win-process-c.md: src/win/process.c lines 1147-1167; libuv chooses never to fail a spawn over job control

## History
- 2026-11-17 b82: created from the libuv Windows process study

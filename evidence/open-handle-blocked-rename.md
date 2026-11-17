---
name: A held file handle made another process's rename fail on Windows
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Keeping a cache pack file open made another process's rename over it fail with EPERM on Windows. The author fixed it by reading the file whole and closing it at once, not by retrying.

## Sources
- notes/items/gh-nodejs-node-issues-66584.md: one of two failed designs in the packed-cache patch; `uv_fs_rename` uses `MoveFileExW` without POSIX semantics

## History
- 2026-11-17 b78: created from Node issue 66584

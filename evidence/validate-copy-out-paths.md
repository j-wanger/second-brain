---
name: Refuse unsafe paths in sandbox output, failing the whole copy
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Treat sandbox output as untrusted: refuse any patch name or path that is absolute, contains .., has a NUL byte, touches .git or creates a symlink out of root. A bad path fails the sync; it is never skipped.

## Sources
- notes/items/gh-mattpocock-sandcastle.md: Sandcastle's syncOutPaths; unmeasured

## History
- 2026-11-16 b22: created from Sandcastle

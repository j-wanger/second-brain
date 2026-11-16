---
name: Seed the sandbox from the exact committed HEAD
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Seed an agent's sandbox by cloning the exact committed HEAD, leaving local changes out, instead of mounting the host tree. The fallback is a capped tarball that skips special files and absolute or escaping symlinks.

## Sources
- notes/items/gh-pi-pod-pipod.md: pipod's workspace-seed.ts and hand-rolled tarball; the note reads it as closing one contamination route, host files outside the task; unmeasured

## History
- 2026-11-16 b23: created from pipod

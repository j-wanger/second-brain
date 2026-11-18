---
name: Cross-session file claims that warn
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Before an edit, a hook checks a shared database for another session's claim on the file; if claimed it warns but allows the edit, otherwise it claims the file for this session.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: file-claims.ts (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study

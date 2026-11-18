---
name: Flag a verifier whose exit status a pipe masks
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Flag a verifier command piped into an output filter (head, tail, grep) and then followed by an echo of success or of the exit code, since that shape reports a pass the command cannot give.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: checks/exit-status.ts, a pure function of the command text

## History
- 2026-11-16 b39: created from ctxlint
- 2026-11-17 b108: Sources line from the ctxlint repo study
- 2026-11-17 f-b108: ctxlint repo-study Sources line removed (verifier b108, log 15466): the gh-yawlabs-ctxlint line already cites checks/exit-status.ts

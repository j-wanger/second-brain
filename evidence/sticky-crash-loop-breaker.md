---
name: A crash-loop breaker stays tripped until an explicit reset
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Trip a breaker after 5 non-zero process exits within 10 s, and keep it tripped until an explicit reset; a reconnect or reattach does not clear it.

## Sources
- sources/repos/Ark0N__Codeman.md: src/session-pty-exit-breaker.ts; one incident saw 114 exits

## History
- 2026-11-17 b88: created from the Codeman repo

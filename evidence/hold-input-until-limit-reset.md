---
name: Hold the next input until a usage limit resets
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On a usage limit, queue the next user input until the stated reset time; with no known reset, re-check after 60 s. A failed usage lookup never discards input or guesses a reset time.

## Sources
- sources/repos/K9i-0__ccpocket.md: packages/bridge/src/session.ts (unmeasured)

## History
- 2026-11-17 b97: created from the ccpocket repo study

---
name: Pin the project root at the session's first reviewed call
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Fix the project root for outside-the-workspace checks at the session's first reviewed call, so an agent's cd into a sensitive folder cannot make that folder the project for its next call.

## Sources
- sources/repos/FailproofAI__failproofai.md: session-root.ts; a cd still changes how relative paths resolve; unmeasured

## History
- 2026-11-17 b93: created from the failproofai repo study

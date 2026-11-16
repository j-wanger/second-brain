---
name: Each new check carries the replayed past failure it must flag
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Give each new fast check, as a fixture, the replayed past failure it would have caught, and admit the check only if it flags that fixture.

## Sources
- notes/items/gh-resharma-contextcov.md: the note's proposal against ContextCov's validate-by-not-crashing

## History
- 2026-11-16 b41: created from the ContextCov repo

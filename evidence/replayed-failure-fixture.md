---
name: Each new check carries the replayed past failure it must flag
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Give each new fast check, as a fixture, the replayed past failure it would have caught, and admit the check only if it flags that fixture.

## Sources
- notes/items/gh-resharma-contextcov.md: the note's proposal against ContextCov's validate-by-not-crashing
- notes/items/gh-dotnet-arcade-blob-main-documentation-build-20analysis-knownissues-md.md: a bot runs each new known-failure pattern against the build linked in its issue and writes the result into the issue

## History
- 2026-11-16 b41: created from the ContextCov repo
- 2026-11-16 b45: Sources line from dotnet Build Analysis Known Issues

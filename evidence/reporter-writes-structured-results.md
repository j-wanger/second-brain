---
name: Read test results from a reporter's JSON file, not from shell output
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Install a reporter plugin per test framework that writes structured JSON results on every run, and have the guard read that file instead of scraping the agent's shell output; a module that failed to load is its own case.

## Sources
- notes/items/gh-nizos-tdd-guard.md: reporters/ and src/storage/FileStorage.ts; the guard never runs tests itself
- sources/repos/nizos__tdd-guard.md: reporters per framework; with no captured output the judge is told tests must run first

## History
- 2026-11-16 b53: created from TDD Guard
- 2026-11-18 b144: Sources line from the TDD Guard repo

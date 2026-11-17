---
name: Read test results from a reporter's JSON file, not from shell output
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Install a reporter plugin per test framework that writes structured JSON results on every run, and have the guard read that file instead of scraping the agent's shell output; a module that failed to load is its own case.

## Sources
- notes/items/gh-nizos-tdd-guard.md: reporters/ and src/storage/FileStorage.ts; the guard never runs tests itself

## History
- 2026-11-16 b53: created from TDD Guard

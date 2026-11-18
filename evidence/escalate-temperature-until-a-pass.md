---
name: Raise sampling temperature only until some test passes
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Sample n completions (default 5, max_tokens 100) at each temperature in a list, lowest first, and stop at the first temperature that yields any passing test.

## Sources
- sources/repos/githubnext__testpilot.md: src/generateTests.ts and src/codex.ts; read, not run

## History
- 2026-11-17 b128: created from the TestPilot repo study

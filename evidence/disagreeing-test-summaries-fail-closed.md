---
name: Two disagreeing test summaries in one output fail closed
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Parse test and lint results from command output with code, and when two summaries in one output disagree, mark the result invalid rather than summing or picking one.

## Sources
- notes/items/gh-qoderai-better-harness.md: result-facts.mjs pulls numeric pytest, jest, vitest and eslint summaries by regex; unmeasured

## History
- 2026-11-16 b47: created from the Better Harness study

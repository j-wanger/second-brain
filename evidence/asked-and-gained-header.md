---
name: Each kept test records what it was asked to cover and what it hit
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Open each kept test file with a header naming the lines and branches it was asked to cover and those it actually newly covered, so each request can be checked against what was delivered.

## Sources
- notes/items/gh-plasma-umass-coverup.md: the # asked: and # gained: header lines (unmeasured)

## History
- 2026-11-16 b57: created from CoverUp
- 2026-11-16 f-b57: attach line logged (verifier b57, unlogged file): the b57 commit created this file with no log line

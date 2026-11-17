---
name: Only a clean parsed test count is a pass
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A deterministic parser of test summaries returns unverified when no test passed, any test was skipped or todo, the counts do not add up, or no tests were collected; only a clean count returns passed.

## Sources
- notes/items/gh-jisuzzzz-haechi.md: tools/verify-default.mjs

## History
- 2026-11-16 b45: created from the haechi study

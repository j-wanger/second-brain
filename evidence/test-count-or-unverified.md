---
name: Only a clean parsed test count is a pass
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A deterministic parser of test summaries returns unverified when no test passed, any test was skipped or todo, the counts do not add up, or no tests were collected; only a clean count returns passed.

## Sources
- notes/items/gh-jisuzzzz-haechi.md: tools/verify-default.mjs
- sources/repos/jisuzzzz__haechi.md: repo study, tools/verify-default.mjs; reported failures count as failed even when the wrapper exits 0

## History
- 2026-11-16 b45: created from the haechi study
- 2026-11-17 b134: Sources line from the haechi repo study

---
name: Write the task spec from the hidden tests
kind: technique
attached_to:
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
Write the task spec from the hidden tests: describe exactly the behaviour they require and the public API they import, never the tests themselves, and nothing the tests do not check.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: realdiff SPEC_GENERATION_PROMPT.txt; commit messages and issues are weak hints, ignored where they disagree with the tests

## History
- 2026-11-17 b113: created from the BOBA-bench repository
- 2026-11-19 b170: moved from score-each-demand to task-instruction-matches-hidden-tests (consolidation): member of the new idea task-instruction-matches-hidden-tests: builds the instruction to match the hidden tests; task construction, not scoring each demand

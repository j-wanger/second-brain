---
name: Write the task spec from the hidden tests
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Write the task spec from the hidden tests: describe exactly the behaviour they require and the public API they import, never the tests themselves, and nothing the tests do not check.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: realdiff SPEC_GENERATION_PROMPT.txt; commit messages and issues are weak hints, ignored where they disagree with the tests

## History
- 2026-11-17 b113: created from the BOBA-bench repository

---
name: Flag tests that kill no mutant as redundancy candidates
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Link each mutant to the tests that covered and killed it, mark each test Killing, Covering or NotCovering, and treat tests that kill nothing as candidates for duplicate or useless tests.

## Sources
- notes/items/gh-stryker-mutator-mutation-testing-elements.md: the metrics library's relate step

## History
- 2026-11-16 b10: created from the mutation-testing-elements schema

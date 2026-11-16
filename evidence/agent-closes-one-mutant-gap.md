---
name: "An agent closes one surviving mutant at a time under fixed rules"
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Hand the agent surviving mutants as work items; it closes one gap per function and re-checks only that mutant. It may not assert internals, mock the unit under test, or edit the code under test to kill a mutant.

## Sources
- notes/items/gh-mizchi-mutator.md: mutator mutation-test-loop skill and --reporter agent; accepting equivalents is an agent judgment

## History
- 2026-11-16 b28: created, from mutator

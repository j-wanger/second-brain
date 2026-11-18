---
name: Ask for reasoning in fixed short fields, not a free dry-run
status: dropped
kind: technique
attached_to:
  - {to: match-instruction-form-to-failure, as: technique}
---
Make the system prompt require reasoning in named fields of one or two sentences each, such as what the code does, test coverage, blind spots, plan and a per-test trace, then parse the answer from a tagged block.

## Sources
- sources/repos/codingWhale13__test-aware-mutants.md: the mutant generator's system prompt replaces a free mental dry-run with these fields (unmeasured)

## History
- 2026-11-17 b119: created from the test-aware-mutants repo study
- 2026-11-17 f-b119: dropped (verifier b119, log 16734: no idea covers structuring a model's reasoning into fixed fields, and the source names no omission failure; one unmeasured instance is not worth a new idea)

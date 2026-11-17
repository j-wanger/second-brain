---
name: Turn zero test counts into their own signal
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Before classifying a tool call's outcome, rewrite each test, failure, error and skip count into a zero or positive token, and the exit code into zero or nonzero, so "0 tests ran" separates from a real pass.

## Sources
- sources/repos/Balanov__verdict.md: src/verdict_tiny/model.py semantic_signals

## History
- 2026-11-17 b89: created from the verdict repo note; an exit 0 with nothing run is not success

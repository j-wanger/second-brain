---
name: Generate property tests from acceptance criteria, linked back
kind: technique
attached_to:
  - {to: revise-self-tests-or-code, as: technique}
---
Extract testable properties from the acceptance criteria and generate property-based tests linked to their requirement and task; when one fails, decide whether the code, the test or the requirement changes.

## Sources
- notes/items/kiro-dev-docs-specs-concepts.md: Kiro correctness docs; optional, IDE only, no library or link format named

## History
- 2026-11-16 b57: created from Kiro specs docs
- 2026-11-16 f-b57: attach line logged (verifier b57, unlogged file): the b57 commit created this file with no log line

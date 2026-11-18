---
name: Drive the whole agent product against an in-memory tracker double
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
An in-memory issue-tracker double with a server and CLI lets an agent drive the whole product end to end with no external services. A skill decides from the diff whether a drive is needed and forbids substitute or placeholder reports.

## Sources
- sources/repos/cyrusagents__cyrus.md: spec/f1/ARCHITECTURE.md and skills/f1-test-drive/SKILL.md (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study

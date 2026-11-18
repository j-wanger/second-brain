---
name: Drive the whole agent product against an in-memory tracker double
kind: technique
attached_to:
  - {to: run-the-change-to-verify, as: technique}
---
An in-memory issue-tracker double with a server and CLI lets an agent drive the whole product end to end with no external services. A skill decides from the diff whether a drive is needed and forbids substitute or placeholder reports.

## Sources
- sources/repos/cyrusagents__cyrus.md: spec/f1/ARCHITECTURE.md and skills/f1-test-drive/SKILL.md (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
- 2026-11-17 f-b121: verifier b121 (log 16863): moved from grade-by-world-evidence to run-the-change-to-verify; driving the product end to end to validate what a diff changed is running the change

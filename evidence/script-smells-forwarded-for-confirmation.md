---
name: A script flags diff smells; reviewers confirm or drop each
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A script scans added diff lines for candidate smells, such as a sleep in a test, and forwards them to the reviewers. Reviewers must confirm or drop each one: a smell is not a finding until the code supports it.

## Sources
- sources/repos/uber__submitqueue.md: .agents/skills/autoreview/scripts/review-scope.py and lenses.md; read, not run

## History
- 2026-11-18 b161: created from the SubmitQueue repo note

---
name: Flag a diff that adds a test-environment check to source code
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Deterministically flag a change that adds a check for the test environment to source code, as a cheap red flag on the change.

## Sources
- notes/items/gh-fallow-rs-fallow.md: fallow diff-risk rule test-only-branch, beside weakened-tests and added-suppression; unmeasured

## History
- 2026-11-16 f-b57: created (verifier b57, missed item): fallow's test-only-branch rule is stated beside the rules the batch stored, and no item covered production code that branches on being under test

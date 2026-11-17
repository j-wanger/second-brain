---
name: "Rerun each test in a fresh container; mixed results mark a flake"
kind: technique
attached_to:
  - {to: check-new-tests-for-flakiness, as: technique}
---
Run each test 30 times in a fresh container with a timeout; it is flaky if it both passed and failed at least once. 30 reruns may miss rare failures.

## Sources
- notes/items/arxiv-org-abs-2601-08998.md: detection method; 30 is not justified

## History
- 2026-11-16 b55: created, from the DBMS generated-test flakiness note

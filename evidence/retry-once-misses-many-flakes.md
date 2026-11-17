---
name: Retry-once flake detection misses many flakes
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Labelling a test flaky when it passes one retry at the same code gave no false positives but many false negatives: a red-then-red result does not show the test is not flaky.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: six proprietary projects, one build system, fixed test order

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study

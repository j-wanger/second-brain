---
name: Assertions read only marker-prefixed lines of child output
kind: technique
attached_to:
  - {to: flaky-defect-sits-in-the-test, as: technique}
---
When a test asserts on a child process's output, have it read only lines carrying a fixed marker prefix, so unrelated child output cannot break the assertion.

## Sources
- notes/items/gh-microsoft-playwright-blob-main-tests-config-commonfixtures-ts.md: Playwright's outputLines keeps only lines starting with %% (unmeasured)

## History
- 2026-11-17 b83: created from the Playwright child-process fixture study

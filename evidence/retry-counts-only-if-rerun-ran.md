---
name: A retry counts only if the failed test ran again
aliases: [fail closed on skipped retry]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
A test that failed and was then skipped on retry counts as failed, and a test that failed but did not run in the next round makes the whole task throw, so a missing rerun never reads as a pass.

## Sources
- notes/items/gh-gradle-test-retry-gradle-plugin.md: Gradle's test-retry plugin defaults; issues #386, #263 and #208 report false errors when data-driven test names change between runs

## History
- 2026-11-16 b9: created from the Gradle test-retry plugin

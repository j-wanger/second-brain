---
name: A retry changes the verdict, never the record of the first failure
aliases: [record before re-running]
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Every failure goes to the reports before any retry, and a passing retry changes only the verdict, so the first-round failure stays visible as a flake.

## Sources
- notes/items/gh-gradle-test-retry-gradle-plugin.md: Gradle's test-retry plugin; the README says retry alone is not a fix and must go with tracking and fixing flakes (unmeasured)

## History
- 2026-11-16 b9: created from the Gradle test-retry plugin

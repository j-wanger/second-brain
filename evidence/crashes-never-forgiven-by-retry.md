---
name: A passing retry never forgives a crash
aliases: [always-failure class]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Classify some failures as never forgiven: segfaults, aborts, kills, sanitizer and crash reports stay failures even if a retry passes. Only other failures may be relabelled flaky.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's isAlwaysFailure: "If it happens in CI, it will happen to our users."

## History
- 2026-11-16 b8: created from Bun's flaky-tests list

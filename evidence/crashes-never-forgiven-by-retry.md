---
name: A passing retry never forgives a crash
aliases: [always-failure class]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Classify some failures as never forgiven: segfaults, aborts, kills, sanitizer and crash reports stay failures even if a retry passes, and deterministic checks are never retried. Only other failures may be relabelled flaky.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's isAlwaysFailure: "If it happens in CI, it will happen to our users."
- notes/items/gh-gradle-test-retry-gradle-plugin.md: a failure in a test excluded from retry keeps the task red; proposed: a fixed check (install check, README check) gets no re-run, since it cannot be flaky without a bug
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: the CI runner's isAlwaysFailure never forgives crashes, sanitizer errors or SIGKILL after three retries 5 to 15 s apart
- notes/items/playwright-dev-docs-api-class-testconfig-test-config-fail-on-flaky-tests.md: snapshot mismatches are marked never-retry and the dispatcher skips them; the note adds never rerunning a red from a deterministic check

## History
- 2026-11-16 b8: created from Bun's flaky-tests list
- 2026-11-16 b9: Sources line from the Gradle test-retry plugin; statement widened to deterministic checks excluded from retry
- 2026-11-16 b46: Sources line from Bun's runner script
- 2026-11-16 b48: Sources line added from the Playwright failOnFlakyTests note

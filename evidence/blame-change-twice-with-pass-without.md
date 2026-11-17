---
name: Blame a change only if a test fails twice with it and passes without it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Run the suites with the change, retry each failed shard in the same configuration, then rerun the still-failing suites without the change; blame the change only if a test failed twice with it and passed without it.

## Sources
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: recipe code _run_tests_with_patch and _run_tests_without_patch

## History
- 2026-11-16 b43: created from Chromium's commit-queue doc

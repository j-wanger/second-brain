---
name: Repeat new and edited tests before merge to catch flakes
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Re-run tests that are new, or whose lines overlap the change's diff, several times before merge, with the repeat count set by duration bucket. A failure in any repeat flags the test flaky before it merges.

## Sources
- notes/items/gh-datadog-dd-trace-js.md: early flake detection (efd-retry-policy.js); buckets under 5 s, 10 s, 30 s, 5 min; read, not run
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: tests new to the flakiness history run 20 times, at most 40 sampled tests, in 20-minute shards
- notes/items/docs-datadoghq-com-tests-flaky-tests-early-flake-detection.md: the vendor docs read with the client code: first-run time sets the count, 10 under 5 s down to none at 5 min or more; by default one passing attempt still exits 0

## History
- 2026-11-16 b36: created from dd-trace-js
- 2026-11-16 b43: Sources line from Chromium's commit-queue doc; statement unchanged
- 2026-11-16 b63: Sources line from Datadog's Early Flake Detection docs; statement unchanged

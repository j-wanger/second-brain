---
name: Retry a failed test in a fresh worker, alone
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After any failure, discard the worker process and run the retry in a fresh one; a stricter mode runs all retries last, one at a time, under an exclusive lock.

## Sources
- notes/items/playwright-dev-docs-api-class-testconfig-test-config-fail-on-flaky-tests.md: Playwright's dispatcher and retryStrategy 'isolated'; unmeasured

## History
- 2026-11-16 b48: created from the Playwright failOnFlakyTests note

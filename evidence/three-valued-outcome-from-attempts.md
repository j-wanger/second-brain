---
name: Derive pass, fail or flaky from a test's attempts
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Derive each test's outcome from all its attempts: only expected results is pass, only unexpected is fail, any mix is flaky; a test with neither is skipped.

## Sources
- notes/items/playwright-dev-docs-api-class-testconfig-test-config-fail-on-flaky-tests.md: Playwright's computeTestCaseOutcome, four lines; flaky counts as ok unless failOnFlakyTests is set

## History
- 2026-11-16 b48: created from the Playwright failOnFlakyTests note

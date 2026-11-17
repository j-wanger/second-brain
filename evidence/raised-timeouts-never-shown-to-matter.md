---
name: Raising a timeout was rarely shown to fix a flake
kind: finding
attached_to:
  - {to: wait-on-the-condition-not-time, as: evidence+}
---
31% of Async Wait fixes only raised a timeout; bisecting the timeout at 100 runs per value, four of five sampled fixes showed 0 failures at every value tried, so the change was never shown to matter.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: Sec. 4.7 (FaTB); five sampled fixes; one test failed 73% at 225 and 0% at 413

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study

---
name: A large project's tip carried about 20,000 flaky tests
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
One large project's tip of tree carried about 20,000 unique flaky tests, and its own doc says automatic retries let flaky tests land.

## Sources
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: count from the doc; no breakdown of how many entered through retries

## History
- 2026-11-16 b43: created from Chromium's commit-queue doc

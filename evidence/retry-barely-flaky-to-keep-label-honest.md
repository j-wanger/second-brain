---
name: Keep retrying barely-flaky tests so the flaky label is re-checked
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Drop failures a history service already flags flaky before retrying, but still retry barely-flaky tests, so their flaky label keeps being re-checked and does not drift.

## Sources
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: _clean_failed_suite_list

## History
- 2026-11-16 b43: created from Chromium's commit-queue doc

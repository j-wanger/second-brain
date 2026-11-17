---
name: Skipping retries when many suites fail cut cycle time for few false rejections
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Skipping retries and blaming the change when 5 or more suites failed gave 2.2% better p90 cycle time against 0.15% more false rejections.

## Sources
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: one internal study; method and sample not given

## History
- 2026-11-16 b43: created from Chromium's commit-queue doc

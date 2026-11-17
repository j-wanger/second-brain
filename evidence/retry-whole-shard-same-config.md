---
name: Retry the whole failed shard, never the failing test alone
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry the whole failed shard in exactly the same configuration, not the failing test alone, since a test run alone often behaves differently and hides order and shared-state causes.

## Sources
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: the doc warns a lone retry often produces different behavior

## History
- 2026-11-16 b43: created from Chromium's commit-queue doc

---
name: Retry the whole failed shard, never the failing test alone
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry the whole failed shard in exactly the same configuration, not the failing test alone, since a test run alone often behaves differently and hides order and shared-state causes.

## Sources
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: the doc warns a lone retry often produces different behavior
- notes/items/gh-gotestyourself-gotestsum.md: the note's proposal (inferred); issue #442 reported race and leak failures always passing alone, unconfirmed since the log showed no rerun

## History
- 2026-11-16 b43: created from Chromium's commit-queue doc
- 2026-11-16 m-b43: merged rerun-leg-keeps-neighbours (b45) here: the same technique, rerun the whole failing group in the same configuration rather than the failed test alone; parallel lanes created both; gotestsum Sources line moved

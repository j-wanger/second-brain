---
name: State failing and flaky criteria as window counts
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Call a test failing at 6 of a sliding 10-run window or 3 consecutive failures; call it flaky with at least 2 pass-and-fail verdicts at the same sources and a 1% rate over about 100. One retry poorly detects flakes.

## Sources
- notes/items/gh-luci-luci-go-blob-main-analysis-readme-md.md: TestStabilityCriteria in project_config.proto; a comment notes a 50% flaky test retried once shows only 25% flaky verdicts (arithmetic, not measured)

## History
- 2026-11-16 b37: created from LUCI Analysis

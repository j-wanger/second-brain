---
name: Label a failure flaky or failed by retrying it up to ten times
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry a failed test up to ten times: failing on every attempt means failed, mixed outcomes mean flaked. Label before counting failures or training on them.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: learning runs, Section V

## History
- 2026-11-16 b32: created from Predictive Test Selection

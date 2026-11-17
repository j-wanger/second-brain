---
name: Test quality, not test count, set the selection gain
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Toxic tests (passed by a generated solution, failed by the canonical one) tracked test accuracy; test quality predicted the gain. Scoring by test count or group size alone did worse; output-only grouping lost to big clusters of trivial wrong answers.

## Sources
- notes/items/arxiv-org-abs-2207-10397.md: CodeT section 4.3 and appendix ablations

## History
- 2026-11-17 b74: created from CodeT

---
name: Overfit patches were less covered by the test they passed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Patches that passed a generated test but failed gold had lower coverage of their changed lines by it (median under 0.8 vs 1.0 for good patches). Allowed either, models mostly edited code, not tests (Claude 18 of 22).

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: Table 4; the authors suggest coverage as an early warning but did not test it

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study

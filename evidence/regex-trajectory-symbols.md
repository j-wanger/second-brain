---
name: Encode each trajectory step as an action-plus-result symbol by regex
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Map each trajectory step by deterministic regex to one of 13 symbols joining the action with the environment's response: locate kinds, clean or broken patch, validation pass or fail, reproduction, setup.

## Sources
- notes/items/arxiv-org-abs-2604-02547.md: Table 1; 18 classification failures out of 9,374; regex rules unpublished

## History
- 2026-11-16 b17: created from Beyond Resolution Rates

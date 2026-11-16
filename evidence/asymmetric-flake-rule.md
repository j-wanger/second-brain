---
name: A differentiating test is stable on one side, failing on the other
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Rerun each candidate test 20 times under both versions; count it as telling them apart only if it always passes under one and fails at least once under the other.

## Sources
- notes/items/arxiv-org-abs-2503-15223.md: PatchDiff framework.py filter_flaky

## History
- 2026-11-16 b25: created from the PatchDiff study

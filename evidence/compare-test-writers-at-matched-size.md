---
name: Compare test-writing variants at matched test count
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
When comparing variants that write tests, record each one's test count beside its kills, and also compare at matched size by drawing random subsets of each variant's tests at a common count.

## Sources
- notes/items/doi-org-10-1145-2568225-2568271.md: the paper's matched-size random subsets, proposed by the note author for comparing test-writing variants
- notes/items/gh-facebookresearch-testgeneval.md: TestGenEval records lines of code and method count of generated tests beside the human tests

## History
- 2026-11-16 b11: created from Coverage Is Not Strongly Correlated with Test Suite Effectiveness
- 2026-11-16 b27: Sources line from the TestGenEval repo

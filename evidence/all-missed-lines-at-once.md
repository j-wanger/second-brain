---
name: Give a test-writing agent every missed line at once
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Feed a test-writing agent the full test output and a coverage report listing every missed line in the file at once, so it can plan several tests per turn instead of one method at a time.

## Sources
- notes/items/arxiv-org-abs-2503-14713.md: TestForge feeds `coverage report -m` output; contrasted with CoverUp's one-item-at-a-time loop, not ablated

## History
- 2026-11-17 b79: created from TestForge; uncovered-lines-feedback names only a change's added lines

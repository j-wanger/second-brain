---
name: One unrelated execution error made a reviewer reject correct patches
kind: finding
attached_to:
  - {to: flaky-results-mislead-agents, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence-}
---
One unrelated execution error in the evidence made the reviewer reject 4 of 5 correct patches.

## Sources
- notes/items/arxiv-org-abs-2610-01023.md: Section 6

## History
- 2026-11-16 b61: created from arXiv 2610.01023
- 2026-11-18 f-assess: attached to grade-by-world-evidence as evidence- (assessment item 6): execution evidence carrying an unrelated failure turned correct work into rejections

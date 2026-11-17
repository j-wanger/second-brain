---
name: Within one repository the agent test-double gap was small
kind: finding
attached_to:
  - {to: agents-add-more-test-doubles, as: evidence-}
---
Within one repository, the agent versus other gap in test-double use was negligible below 50 agent commits (Cliff's delta 0.002); at 50 or more it was 36% against 28%, a small effect (delta 0.252).

## Sources
- notes/items/arxiv-org-abs-2602-00409.md: Section 3

## History
- 2026-11-17 b79: created from the over-mocking study; much of the pooled gap does not hold inside a repository

---
name: Agent commits touched tests and added doubles more often than others
kind: finding
attached_to:
  - {to: agents-add-more-test-doubles, as: evidence+}
---
Across 2,168 repositories, 23% of agent commits touched tests against 13% of other commits, and 36% of agent test commits added test doubles against 26%. Frequency only, with no control for task type.

## Sources
- notes/items/arxiv-org-abs-2602-00409.md: Section 3; 48,563 agent commits among 1,254,878 commits from 2025

## History
- 2026-11-17 b79: created from the over-mocking study

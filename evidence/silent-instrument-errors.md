---
name: Silent harness errors reorder leaderboards
aliases: [ungraded scored as zero, double-counted cost]
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
One agent was graded in 51% of episodes against 98%; ungraded episodes scored zero. Grading them lifted it from 0.30 to 0.43, turning a 13-point gap into a tie. Summing nested spans exactly doubled cost in 70 of 134 runs.

## Sources
- notes/items/arxiv-org-abs-2611-04399.md: Silent Instrument Errors, sections 3.1-3.3; grader-replayed gold actions also sat in 68% of agent records; about 41 records per cell, so direction only

## History
- 2026-11-16 b4: created from Silent Instrument Errors Reorder Agent Leaderboards

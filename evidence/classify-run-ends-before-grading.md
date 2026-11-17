---
name: Sort each run's ending into named classes before judging it
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Before judging compliance, sort each failed run into named classes, such as instructions not loaded or no work done, so those runs are not graded as violations.

## Sources
- notes/items/arxiv-org-abs-2611-04367.md: classify() in the dataset's runner, e.g. failed_instructions_not_loaded and failed_no_work

## History
- 2026-11-16 b59: created from the AGENTS.md wording paper

---
name: Drop constructed items that leak their construction or are already obvious
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
After planting a failure, drop items whose content leaks construction artifacts, such as text mentioning the injection prompt, and items where the right answer is already obvious in context before the planted step.

## Sources
- notes/items/arxiv-org-abs-2607-09996.md: Who&When Pro filters, Section 3.3

## History
- 2026-11-17 b79: created from Who&When Pro

---
name: Remove one component at a time from the current best configuration
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When the best configuration so far holds several components, add arms that each remove one of them, a cheap alternative to a full factorial; pair a large component with a length-matched filler arm.

## Sources
- notes/items/arxiv-org-abs-2605-05716.md: the note's proposal after the factorial study; a full factorial at 100 items per arm gave intervals of about ±0.1

## History
- 2026-11-17 b80: created from the prompt-component factorial study

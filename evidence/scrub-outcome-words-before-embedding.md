---
name: Scrub outcome words from trajectories before embedding them
kind: technique
attached_to:
  - {to: subset-stratified-by-past-outcome, as: technique}
---
Before embedding trajectories to select items, remove pass and fail words found by keyness statistics and by hand, then check with a classifier that the outcome can no longer be read from the text.

## Sources
- notes/items/arxiv-org-abs-2609-24928.md: Section 4.2, G² keyness, hand removal and a TF-IDF classifier check in sanitize_*.py

## History
- 2026-11-17 b77: created from the subset selection paper

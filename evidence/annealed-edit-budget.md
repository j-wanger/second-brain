---
name: Anneal how many edits a candidate may bundle
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Allow up to 4 edits per candidate early and anneal on a cosine schedule to 1 over 20 rounds; bounce any submission declaring more edits than the budget.

## Sources
- notes/items/gh-google-research-rrsi.md: rrsi/schedule.py; the edit count is self-declared and a model critic checks for undeclared bundling

## History
- 2026-11-16 b21: created from RRSI

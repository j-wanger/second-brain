---
name: A loop detector caught stuck runs but not confident wrong ones
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A loop detector (any 3-command sequence repeated 3+ times) caught all 5 of one model's stuck, no-submit tasks but not confident wrong submissions; short runs correlated only weakly with silent failure (r = -0.26).

## Sources
- notes/items/arxiv-org-abs-2603-25764.md: Section 5.5; process signals cannot stand in for an executed check

## History
- 2026-11-16 b65: created from the silent semantic failures preprint

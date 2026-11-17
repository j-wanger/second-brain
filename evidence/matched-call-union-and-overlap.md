---
name: Compare two reviewers by union recall at matched calls plus overlap
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
To judge whether a second, different checker adds anything, compare union recall at a matched number of calls against two runs of one checker, and report the Jaccard overlap of what each catches.

## Sources
- notes/items/arxiv-org-abs-2610-01471.md: Section 5.2 design; the note marks it a cheap metric for a two-agent comparison

## History
- 2026-11-16 b65: created from the cross-model review paper

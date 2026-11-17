---
name: Check that a required action happened
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Since agents under instruction load mostly drop instructions rather than bend them, write checks that test a required action happened, such as a check being run; absence is easy to detect deterministically.

## Sources
- notes/items/arxiv-org-abs-2507-11538.md: the note's reading of the omission result

## History
- 2026-11-16 b58: created from IFScale (arXiv 2507.11538)

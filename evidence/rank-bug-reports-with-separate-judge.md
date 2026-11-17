---
name: Rank bug reports with a separate judge rubric
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
A separate model judge scores each bug report 0-5 on each of obviousness, input reasonableness and maintainer defensibility (max 15), and reports are ranked by that score.

## Sources
- notes/items/red-anthropic-com-2026-property-based-testing.md: paper/score_rubric_final.md

## History
- 2026-11-16 b58: created from the Anthropic red team property-based testing post

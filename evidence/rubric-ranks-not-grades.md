---
name: "Use a model rubric only to rank reports for human review"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Score each bug report with a model on obviousness, input reasonableness and maintainer defensibility, 0-5 each, and use the total only to order reports for human review, not as the grade; inter-rater kappa was 0.31.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: scoring.py, paper/score_rubric_final.md
- notes/items/red-anthropic-com-2026-property-based-testing.md: paper/score_rubric_final.md

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 m-b55: merged in rank-bug-reports-with-separate-judge (b58, the same three-part 0-5 report rubric from score_rubric_final.md, used to rank reports); its Sources line moved here

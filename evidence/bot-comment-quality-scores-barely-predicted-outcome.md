---
name: Judged quality of bot review comments barely predicted pull request outcome
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Model-scored relevance, clarity and conciseness of bot review comments showed almost no link to resolution time, and only tiny opposite-direction links to acceptance (relevance rho -0.09, conciseness rho 0.06).

## Sources
- notes/items/arxiv-org-abs-2604-24450.md: Spearman on a binary merged outcome; no ground truth on whether comments were right

## History
- 2026-11-17 b84: created from the reviewer-bot feedback study

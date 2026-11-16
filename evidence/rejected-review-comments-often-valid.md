---
name: "Four in ten rejected review comments were valid"
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence-}
---
42.0% of rejected bot review comments were valid but clashed with the developer's design or taste, so a rejection is not the same as a wrong finding, and a gate tuned on rejection would suppress real issues.

## Sources
- notes/items/arxiv-org-abs-2607-03316.md: model-labelled rejection reasons; answered comments only

## History
- 2026-11-16 b42: created from the review-comment reply study

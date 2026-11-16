---
name: "Most answered bot review comments were rejected, most rejections invalid"
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Of 31,073 answered bot review comments, 36.4% were accepted, 7.3% triggered discussion and 56.3% were rejected; 58.0% of rejections were invalid (false positive 43.3%, out of scope 10.0%, redundant 4.7%).

## Sources
- notes/items/arxiv-org-abs-2607-03316.md: only comments that got a human reply; one vendor; open-source repos; labels mostly from a model trained on 297 human labels

## History
- 2026-11-16 b42: created from the review-comment reply study

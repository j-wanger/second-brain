---
name: "Review false positives came from misreading code or lacking context"
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Bot review false positives came 43.4% from misreading the code under review, 43.0% from lacking a view of the system design and 10.3% from lacking a view across files; redundant comments often missed already-open issues.

## Sources
- notes/items/arxiv-org-abs-2607-03316.md: answered comments only; one vendor

## History
- 2026-11-16 b42: created from the review-comment reply study

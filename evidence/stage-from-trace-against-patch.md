---
name: Bucket a failed run by stage from its trace against the reference patch
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Compute precision and recall of files viewed, functions seen and functions edited against the reference patch, then bucket each failure by a cascading 0.5 recall threshold: Search, Read, Edit-Target or Edit-Quality.

## Sources
- notes/items/arxiv-org-abs-2603-24631.md: Section 2.2 and 4.1, one linear pass, no model judge; needs a reference patch, and parsing bash commands is fragile

## History
- 2026-11-16 b54: created from TRAJEVAL

---
name: Filter review comments with a delete-only second call that sees only the diff
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Filter review comments with a second call that sees only the diff and the comments, can only delete, defaults to approving all, and may never remove memory-safety, concurrency or behaviour-change comments.

## Sources
- notes/items/arxiv-org-abs-2608-09290.md: OpenCodeReview paper 3.4; an unparseable reply removes nothing; no measured false-block rate

## History
- 2026-11-16 b33: created from OpenCodeReview

---
name: Filter review comments with a delete-only second call that sees only the diff
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Filter review comments with a second call that sees only the diff and the comments, can only delete, defaults to approving all, and may never remove memory-safety, concurrency or behaviour-change comments.

## Sources
- notes/items/arxiv-org-abs-2608-09290.md: OpenCodeReview paper 3.4; an unparseable reply removes nothing; no measured false-block rate
- sources/repos/alibaba__open-code-review.md: review_filter prompts remove only comments the diff proves wrong, default approve, protected subjects never removed

## History
- 2026-11-16 b33: created from OpenCodeReview
- 2026-11-17 b112: Sources line from the open-code-review repo study

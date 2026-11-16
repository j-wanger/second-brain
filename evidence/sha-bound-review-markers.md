---
name: Reviewers emit markers bound to the reviewed commit
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Each reviewer always emits a reviewed marker naming the commit, and a block marker only with trigger, outcome and anchor lines; a missing reviewed marker for the current head fails closed.

## Sources
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: docs/ci/ci-and-reviews.md; a block marker missing those lines is dropped and reads as a pass, so a malformed block fails open

## History
- 2026-11-16 b39: created from the KiroCrew post

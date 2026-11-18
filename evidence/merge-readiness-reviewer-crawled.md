---
name: A merge-readiness framed task reviewer crawled the repository
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence+}
---
A per-task reviewer whose prompt asked about merge readiness did branch-scale work: 7/8 quality reviewers ran repo-wide greps and cost 4-8x spec reviewers, whose "Only read files in this diff" guard kept them to 6-16 tool calls.

## Sources
- sources/repos/obra__superpowers.md: docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md; two real local sessions

## History
- 2026-11-18 b145: created from the superpowers repo study

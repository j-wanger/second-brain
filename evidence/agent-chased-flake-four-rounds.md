---
name: A coding agent chased a flaky test through four rounds
kind: finding
attached_to:
  - {to: flaky-results-mislead-agents, as: evidence+}
---
A coding agent blamed its change for a flaky test and added a needless handler, then hit a second flake: four rounds, two regressions, 40 minutes, zero real bugs; a manual retry went green.

## Sources
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: single anecdote from a merge-queue vendor

## History
- 2026-11-16 b64: created from Danjou's CI-for-agents post

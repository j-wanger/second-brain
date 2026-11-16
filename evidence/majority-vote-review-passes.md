---
name: Drop review findings that only one of several shuffled passes found
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Run several review passes in parallel, each with a randomized diff order, drop bugs found by only one pass by majority vote, then filter by category, validate false positives with a model and dedupe against earlier runs.

## Sources
- notes/items/cursor-com-blog-building-bugbot.md: eight passes at launch; the vendor later moved past this pipeline to an agentic reviewer

## History
- 2026-11-16 b34: created from the Bugbot post

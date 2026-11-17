---
name: Search/replace edits beat unified diffs for a repair agent
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
For a production repair agent, having the model write search/replace blocks that code applies beat having it write unified diffs by 23 points.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: Table II, Meta's PatchGen set
- conflicts with: unified-diff-cut-lazy-comments

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
- 2026-11-17 b87: conflicts line added: aider's laziness benchmark found unified diffs beat SEARCH/REPLACE blocks; statement unchanged

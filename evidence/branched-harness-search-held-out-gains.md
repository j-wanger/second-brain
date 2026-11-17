---
name: Branched harness search raised held-out scores, mostly on one setting
kind: finding
attached_to:
  - {to: search-from-an-archive, as: evidence+}
---
Searching harnesses in two branches with pruned case sets raised held-out scores: Math with Gemini 46.0 to 62.0, Math with Sonnet 29.0 to 30.5, Terminal-Bench 2.0 44.8 to 50.0, SWE-bench Lite 63.6 to 66.0.

## Sources
- notes/items/arxiv-org-abs-2609-37834.md: Table 1; single runs, no significance tests; the Terminal-Bench gain is three of 58 tasks and the Sonnet math gain three of 200; total tokens 1.5x to 2.2x the single-branch search

## History
- 2026-11-16 b56: created from the branched harness search paper

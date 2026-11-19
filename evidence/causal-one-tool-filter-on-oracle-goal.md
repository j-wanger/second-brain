---
name: Showing only the next needed tool beat all tools, given an oracle goal
kind: finding
attached_to:
  - {to: tool-exposure-timing, as: evidence+}
  - {to: keep-loaded-context-small, as: mixed}
---
On 102 synthetic tasks over four models, all tools gave 0.83 success at 24,569 tokens per task, keyword top-5 0.61, state-aware 0.65, and one tool per step on the causal path 0.99 at 2,405 tokens.

## Sources
- notes/items/arxiv-org-abs-2606-06284.md: CMTF; the goal state is a hand-written oracle, distractors label themselves, mocks ignore arguments, gold chains align with contracts by construction
- conflicts with: retrieved-tools-beat-all-tools
- sources/repos/R-Suresh__ToolChoiceConfusion.md: repo tables/summary_aggregate.tex and results CSVs; the run config lists different models than the results files

## History
- 2026-11-17 b84: created from the causal minimal tool filtering paper
- 2026-11-17 f-b84: also attached as evidence- to keep-loaded-context-small, and a conflicts-with line added for retrieved-tools-beat-all-tools (verifier b84, log 12787): keyword top-5 (0.61) did worse than all tools (0.83), where keyword pre-filtering beat all tools in that item
- 2026-11-17 b103: Sources line from the ToolChoiceConfusion repo
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)

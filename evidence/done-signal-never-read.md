---
name: A review loop's done signal went where the exit check never looked
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
The reviewer's done marker landed in a field the loop's exit check never read, so every task hit the three-round cap; in 6 of 30 tasks rounds after the done signal took 23% to 56% of tokens, 7.7% overall.

## Sources
- notes/items/arxiv-org-abs-2601-14470.md: the note author's reading of the framework source and released logs; whether later rounds helped was not checked

## History
- 2026-11-16 b11: created from Tokenomics
- 2026-11-19 b169: moved from check-the-scoring-instrument to answers-code-reads-go-through-typed-tools (consolidation): loop control code missed the agent's done field; control code, not grading, logging or costing

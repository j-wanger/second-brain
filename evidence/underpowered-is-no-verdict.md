---
name: Report "underpowered, no verdict" apart from "rejected"
aliases: [minimum detectable effect beside each verdict]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Report the minimum detectable effect beside every promote or reject call, and make "underpowered, no verdict" a third outcome separate from "rejected".

## Sources
- notes/items/arxiv-org-abs-2010-06595.md: proposed by the note author after Card et al.; untested
- notes/items/anthropic-com-research-statistical-approach-to-model-evals.md: the note's arithmetic: with an exact two-sided sign test at alpha 0.05, fewer than 6 discordant cells can never reach significance (5 of 5 gives p = 0.0625), so print the smallest detectable margin before spending; CLT errors and t-tests do not fit tens of items

## History
- 2026-11-16 b7: created from With Little Power Comes Great Responsibility
- 2026-11-16 b15: Sources line from Anthropic's statistical-evals post

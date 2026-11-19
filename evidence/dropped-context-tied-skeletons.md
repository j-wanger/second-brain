---
name: Dropping surrounding code tied skeletons at a fifth of the tokens
kind: finding
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: evidence+}
---
With edit files given by oracle, one-shot edits resolved 25/70 with surrounding code dropped, 23/70 with class skeletons (p=0.75) and 19/70 with whole files (p=0.07), at 19K vs 94K tokens per resolve.

## Sources
- notes/items/arxiv-org-abs-2607-09691.md: Sonnet 4.6, one shot, no test runs, Python only; compressed arms leak the edit location, so all arms are ceilings; a 215-token call-flow slice added gave 26/70, not significant (p=0.375)

## History
- 2026-11-16 b18: created from the act-context study
- 2026-11-17 b132: Sources line added from the act-context repository note
- 2026-11-18 f-b132: integrallis__act-context line removed (verifier b132, log 18260): the log's own why says the paper gives the same results; counted twice
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): surrounding-code part choice in one-shot edit prompts

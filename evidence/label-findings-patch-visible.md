---
name: Label each missed finding by whether the patch alone showed it
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
When replaying changes that lost a review round, mark whether each reviewer finding was visible in the patch alone; few patch-visible misses rule out a patch-only critic by evidence before one is built.

## Sources
- notes/items/developers-googleblog-com-en-meet-jules-sharpest-critic-and-most-valuable-ally.md: proposed by the note author for a replay already planned (inferred)

## History
- 2026-11-17 b75: created from the Jules critic post
- 2026-11-17 f-b75: moved from run-the-change-to-verify to error-analysis-before-evaluators (verifier b75, log 11590): labelling real misses before building a checker is error analysis; the technique runs nothing

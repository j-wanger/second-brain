---
name: Let cost only break ties among good candidates
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
In prompt selection, a candidate wins if its mean reward gain exceeds one paired SE, or is within one SE and cheaper; in RL, cost only re-ranks successful runs, never a second reward term.

## Sources
- notes/items/arxiv-org-abs-2609-37725.md: clm_icl/evolve.py and stepwise GRPO, Section 4.2
- conflicts with: efficiency-advantage-on-edit-turns

## History
- 2026-11-16 b30: created from Context Language Models
- 2026-11-16 b40: Sources line from TestDino's harness overhead benchmark
- 2026-11-16 f-b40: Sources line from testdino-com-blog-harness-overhead-benchmark removed (verifier b40, log 5776): the post selects nothing by cost; the tie-break is the note's plan, held as an applies line
- 2026-11-17 b125: Sources line added from the Context Language Models repo study
- 2026-11-17 f-b125: verifier b125 (log 17329): Context Language Models repo Sources line removed; the paper-note line already cites clm_icl/evolve.py
- 2026-11-17 f-b125: conflict with efficiency-advantage-on-edit-turns recorded (verifier b125, logs 17329 and 17332): the same repository's RL patch adds a weighted efficiency term

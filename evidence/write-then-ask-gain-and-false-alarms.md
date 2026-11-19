---
name: A write-then-ask agent asked more on flawed specs and lost accuracy on clean ones
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: mixed}
---
A write-then-ask agent raised the asking rate by 58 points and Pass@1 by 8 on flawed specs, but asked needless questions on clean ones, so its Pass@1 on the original problems fell well below the bare model.

## Sources
- notes/items/arxiv-org-abs-2406-00215.md: Okanagan on ChatGPT; Sections 4.1 and 4.2
- sources/repos/jie-jw-wu__human-eval-comm.md: repo README table, ChatGPT base: asking rate 14.21% to 72.73%, Pass@1 on flawed specs 31.34% to 39.62%, on originals 65.58% to 27.45%; runs not stated, and the README does not discuss the drop

## History
- 2026-11-16 b41: created from the HumanEvalComm paper
- 2026-11-17 b133: Sources line from the HumanEvalComm repo study; statement unchanged
- 2026-11-18 x: attached both for and against ask-before-acting-when-ambiguous; now one mixed attachment (owner ruling: mixed type)

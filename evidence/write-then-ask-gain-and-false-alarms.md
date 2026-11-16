---
name: A write-then-ask agent asked more on flawed specs and lost accuracy on clean ones
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
  - {to: ask-before-acting-when-ambiguous, as: evidence-}
---
A write-then-ask agent raised the asking rate by 58 points and Pass@1 by 8 on flawed specs, but asked needless questions on clean ones, so its Pass@1 on the original problems fell well below the bare model.

## Sources
- notes/items/arxiv-org-abs-2406-00215.md: Okanagan on ChatGPT; Sections 4.1 and 4.2

## History
- 2026-11-16 b41: created from the HumanEvalComm paper

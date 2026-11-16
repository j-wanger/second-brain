---
name: Run pairwise judgments in both orders
aliases: [position bias, order swap]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Ask a pairwise judge twice with the options swapped and count a flip as no verdict. Swapping order flipped GPT-4 in 25% of pairs, GPT-3.5 in 58%, Llama 2 in 89%, larger than self-preference for weaker models.

## Sources
- notes/items/arxiv-org-abs-2404-13076.md: Section 2.5 order bias; the paper averages over both orders

## History
- 2026-11-16 b4: created from LLM Evaluators Recognize and Favor Their Own Generations

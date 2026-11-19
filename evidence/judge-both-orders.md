---
name: Run pairwise judgments in both orders
aliases: [position bias, order swap]
kind: technique
attached_to:
  - {to: vary-what-should-not-matter-to-a-judge, as: technique}
---
Ask a pairwise judge twice with the options swapped and average the two. Swapping order flipped GPT-4 in 25% of pairs, GPT-3.5 in 58%, Llama 2 in 89%, larger than self-preference for weaker models.

## Sources
- notes/items/arxiv-org-abs-2404-13076.md: Section 2.5 order bias; the paper averages over both orders
- sources/repos/ArjunPanickssery__self_recognition.md: experiments.py queries forward and backward orders and averages the same candidate's token probability across both (code, no numbers in text)

## History
- 2026-11-16 b4: created from LLM Evaluators Recognize and Favor Their Own Generations
- 2026-11-16 f4: verifier b4 found "count a flip as no verdict" unsupported (the paper averages both orders); statement fixed and moved from grader-surfaces-uncertainty to independent-verifier, as a way to measure a judge
- 2026-11-17 b88: Sources line from the paper's code repo; statement unchanged
- 2026-11-19 b168: moved from independent-verifier to vary-what-should-not-matter-to-a-judge (promotion pass): order bias is not about who made the work

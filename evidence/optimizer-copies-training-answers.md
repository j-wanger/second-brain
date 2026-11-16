---
name: Prompt optimizers copy training answers into the prompt
aliases: [prompt-level memorization, known benchmark facts]
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
A reflective optimizer wrote verbatim training questions with answers into the prompt from the first accepted edit: 52% of the winning orchestrator prompt, 39% of the researcher prompt. They added only 0.090 on their own questions, no better than held-out.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: prompt autopsy and topic-shared ablation; held for an LLM-judged citation reward, and leaks could pay where a hint directly solves an item

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper

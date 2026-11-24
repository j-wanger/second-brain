---
name: Optimizing scaffold and weights together can beat either alone
aliases: [joint prompt and weight optimization, fast-slow training, BetterTogether]
kind: tradeoff
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: improve-scaffold-before-weights, type: contrasts, why: "shared: what to change, scaffold or weights; differs: that one prefers scaffold edits because their credit stays traceable, this one composes both levers for a larger gain at the cost of that credit"}
  - {to: finetune-on-agent-trajectories, type: overlaps, why: "shared: weight edits raise a model's score; differs: that one tunes weights alone on agent trajectories, this one alternates or combines weight tuning with prompt optimization"}
---
Where the model's weights can be trained, optimizing its prompts and its weights together, such as interleaving prompt optimization with fine-tuning or RL, can beat either lever alone. The joint gain does not show which lever earned it.

## Implementations
- sources/web/arxiv-2407-10930.md: BetterTogether optimizes a language-model pipeline's prompts and its weights together, weight tuning on traces bootstrapped from the program itself, and compares that with each lever alone

## History
- 2026-11-24 b183: created from three web sources (BetterTogether, Fast-Slow Training, a Databricks GEPA study), each measuring a combined prompt and weight method against weights alone; closes the b181 hold (stanfordnlp/dspy item 30) whose store_gap said no idea covers composing scaffold and weight optimization

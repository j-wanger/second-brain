---
name: On 7-8B models in LM pipelines, optimizing weights and prompts together beat either alone
kind: finding
attached_to:
  - {to: optimize-scaffold-and-weights-together, as: evidence+}
---
On multi-hop QA, math reasoning and feature-based classification with mistral-7b, llama-2-7b and llama-3-8b, optimizing a pipeline's weights and prompts together beat weights alone by up to 60% and prompts alone by up to 6%, averaged across models and tasks.

## Sources
- sources/web/arxiv-2407-10930.md: Soylu, Potts and Khattab (BetterTogether); 'up to' figures; LM pipelines, not multi-step agents; weight tuning uses traces bootstrapped from the program itself

## History
- 2026-11-24 b183: created; evidence+ on optimize-scaffold-and-weights-together

---
name: Make mutants by perturbing the task intent and implementing it
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Mask each token of the natural-language task description in turn, let a masked language model fill it to get a perturbed intent, and have a model implement each; implementations that fail tests are mutants modelling spec misreadings.

## Sources
- notes/items/arxiv-org-abs-2607-05149.md: Hamidi, Khanfir and Papadakis, BERT fill and GPT-3.5-turbo at temperature 0.8; no equivalent-mutant filter, prompts unpublished, no code

## History
- 2026-11-17 b79: created from the intent-based mutation testing paper

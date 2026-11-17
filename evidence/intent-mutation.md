---
name: Make mutants by perturbing the task intent and implementing it
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Mask each token of the task description in turn, let a masked language model fill it to get a perturbed intent, and have a model implement each; every valid implementation is a mutant, killed or alive, with no equivalent-mutant filter.

## Sources
- notes/items/arxiv-org-abs-2607-05149.md: Hamidi, Khanfir and Papadakis, BERT fill and GPT-3.5-turbo at temperature 0.8; no equivalent-mutant filter, prompts unpublished, no code
- notes/items/arxiv-org-abs-2607-05149.md: Section V, 29 HumanEval-x Java problems: 2357 intent mutants, 91% valid (1524 killed, 620 alive), against 27.6% of 3608 muBert mutants; intent mutants were far larger edits (1-BLEU 0.67 vs 0.03)

## History
- 2026-11-17 b79: created from the intent-based mutation testing paper
- 2026-11-17 f-b79: statement corrected (verifier b79, log 12153): every valid intent implementation is a mutant, killed or alive, with no equivalent filter; 'fail tests' was the separate ooIntMut rule. Validity and edit-size numbers folded in from intent-mutants-mostly-valid (log 12154)

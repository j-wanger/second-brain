---
name: A zero-shot 12B model labelled review comments close to a human
status: dropped
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
A zero-shot Gemma 3 12B labeller, given PR title, diff hunk and comment, matched 571 hand labels with exact match 0.786, macro F1 0.776 and kappa 0.735.

## Sources
- notes/items/arxiv-org-abs-2601-19287.md: one annotator; the abstract and body give different Jaccard figures

## History
- 2026-11-16 b66: created from the MSR review-themes study
- 2026-11-17 f-b66: dropped (verifier b66, log 10246): the 12B offline labeller is compared only with one human, not a larger model, and is not a helper to a main agent

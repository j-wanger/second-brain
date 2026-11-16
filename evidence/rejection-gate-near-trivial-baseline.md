---
name: "A review rejection gate barely beat always saying reject"
kind: finding
attached_to:
  - {to: trivial-baseline-beside-skewed-scores, as: evidence+}
---
Predicting which review comments get rejected, a LoRA model reached F1 0.76, ModernBERT 0.66-0.68 and a prompted frontier model 0.06-0.24; always saying reject scores F1 0.68 on the 297-item test set, which the paper never reports.

## Sources
- notes/items/arxiv-org-abs-2607-03316.md: trivial baseline computed by the note from the released labels (154 of 297 rejected); no confidence interval

## History
- 2026-11-16 b42: created from the review-comment reply study

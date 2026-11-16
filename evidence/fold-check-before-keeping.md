---
name: Keep a fitted setting only if its gain holds across folds
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
---
Keep a fitted setting only if it beats the original and the gain holds across a 5-fold check on the training set; otherwise restore the original.

## Sources
- notes/items/gh-stanfordnlp-dspy.md: ReAnchor's calibrate.py (FOLDS = 5), experimental; unmeasured

## History
- 2026-11-16 b23: created from DSPy

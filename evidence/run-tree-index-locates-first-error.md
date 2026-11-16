---
name: A tree index of a run helped locate its first critical error
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Indexing a run as a tree of state changes raised step-level F1 for finding the error-critical step from about 16-19% (a model reading raw logs) to 46-48%, with fewer tokens; the ablation credits the tree with 18.3 points.

## Sources
- notes/items/arxiv-org-abs-2604-11641.md: CodeTracer Tables 3-4; author-made labels; the note suspects the runner built the tree from gold annotations, so the tree gain may be inflated

## History
- 2026-11-16 b17: created from CodeTracer

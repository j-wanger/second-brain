---
name: Code health split outcomes first but classified them poorly
kind: finding
attached_to:
  - {to: healthy-code-breaks-less, as: evidence+}
---
In decision trees over code health, perplexity and size, health was the root split in all five (near 8.3 to 9.2), but AUC was only 0.54 to 0.57; the odds ratio for passing was 1.2 to 1.4 per standard deviation.

## Sources
- notes/items/arxiv-org-abs-2601-02200.md: RQ3, Table 4, five medium open models on contest code

## History
- 2026-11-17 b74: created from the CodeHealth refactoring study

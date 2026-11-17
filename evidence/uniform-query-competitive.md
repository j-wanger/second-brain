---
name: Uniform item sampling was competitive with adaptive query rules
kind: finding
attached_to:
  - {to: adaptive-eval-gain-is-early, as: evidence+}
---
In synthetic sequential evaluation of model accuracy, no query rule won in every setting; uniform sampling with a betting band was competitive everywhere, and growth-oriented sampling with betting did much worse than uniform even with an oracle.

## Sources
- notes/items/arxiv-org-abs-2607-17409.md: section 6, synthetic only: 500 questions from a factor model fitted on MMLU-Pro, 5 to 8 ground-truth draws; the authors call it preliminary

## History
- 2026-11-17 b76: created from the anytime-valid LLM evaluation paper

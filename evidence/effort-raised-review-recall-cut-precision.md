---
name: Top reasoning effort raised review recall but cut precision, at higher cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
For single-call code review on 50 PRs, the highest effort level raised recall significantly for 13 of 18 models but cut precision significantly for 11, mostly through more findings; cost rose x1.1 to x3.5.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: reports/full-r123/blog_numbers.txt; F2 gain significant for 8 models; paired bootstrap over PRs; LLM judges; public PRs possibly in training data; one prompt for all models

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study

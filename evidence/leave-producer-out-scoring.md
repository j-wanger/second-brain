---
name: Score with each label producer left out
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
---
When gold labels come from several producers, also score each system with each producer's labels left out, so a system is not favoured by labels it or its kin produced.

## Sources
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench ships an exclude-producer option for leave-producer-out scoring; unmeasured
- sources/repos/review-bench__ReviewBench.md: repo study of scripts/eval/exclude-producers.ts: golden findings dropped by producer prefix before matching, and the golden hash changes with the filter (unmeasured)

## History
- 2026-11-16 b29: created from the ReviewBench post
- 2026-11-18 b152: Sources line from the ReviewBench repo study

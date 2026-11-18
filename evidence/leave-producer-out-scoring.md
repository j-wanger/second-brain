---
name: Score with each label producer left out
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
---
When gold labels come from several producers, also score each system with each producer's labels left out, so a system is not favoured by labels it or its kin produced.

## Sources
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench ships an exclude-producer option for leave-producer-out scoring; unmeasured

## History
- 2026-11-16 b29: created from the ReviewBench post
- 2026-11-18 b152: Sources line from the ReviewBench repo study
- 2026-11-18 f-b152: verifier b152 (log 20325): the same repository's same claim is already cited on this item: the ReviewBench post note already cites the exclude-producer option; review-bench__ReviewBench line removed; statement unchanged

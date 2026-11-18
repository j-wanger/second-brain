---
name: A review benchmark's gold findings came mostly from two model producers
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence+}
---
Of 2,623 gold true-positive review findings, 45.2% came from the benchmark owner's own reviewer and 46.0% from one model; human comments gave 1.5% and a static analyzer 0.3%.

## Sources
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench methodology 5.5; the gold set is mostly model output, labeled by a fixed model classifier
- sources/repos/review-bench__ReviewBench.md: repo study, docs/METHODOLOGY.md producer table over 219 PRs; it also gives each producer's true-positive rate, counted after deduplication, so not a standalone evaluation of any producer

## History
- 2026-11-16 b29: created from the ReviewBench post
- 2026-11-18 b152: Sources line from the ReviewBench repo study

---
name: A review benchmark's gold findings came mostly from two model producers
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence+}
---
Of 2,623 gold true-positive review findings, 45.2% came from the benchmark owner's own reviewer and 46.0% from one model; human comments gave 1.5% and a static analyzer 0.3%.

## Sources
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench methodology 5.5; the gold set is mostly model output, labeled by a fixed model classifier

## History
- 2026-11-16 b29: created from the ReviewBench post
- 2026-11-18 b152: Sources line from the ReviewBench repo study
- 2026-11-18 f-b152: verifier b152 (log 20323): the same repository's same claim is already cited on this item: the ReviewBench post note already cites methodology 5.5 for this finding; review-bench__ReviewBench line removed; statement unchanged

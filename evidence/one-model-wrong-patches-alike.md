---
name: One model's wrong patches for a task were near copies
kind: finding
attached_to:
  - {to: vary-noise-sources-across-repeats, as: evidence+}
---
One model's five wrong patches for a task overlapped far more than unrelated patches (diff overlap 0.27 against 0.01). Two models shared failing tasks at Jaccard 0.49, and 16 tasks trapped only one model.

## Sources
- notes/items/arxiv-org-abs-2603-25764.md: Section 5.4; independent runs, not agents acting together; 50 tasks

## History
- 2026-11-16 b65: created from the silent semantic failures preprint
- 2026-11-17 f-b65: moved from same-model-swarms-fail-together to vary-noise-sources-across-repeats (verifier b65, log 10009): independent runs of one model, not copies acting together; repeats of one model are correlated

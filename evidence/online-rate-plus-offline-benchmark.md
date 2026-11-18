---
name: Pair a live online metric with an offline benchmark of annotated bugs
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Judge changes to a checker in two loops: online by the live rate of acted-on findings, offline on a benchmark of real code diffs with human-annotated bugs.

## Sources
- notes/items/cursor-com-blog-building-bugbot.md: the offline benchmark is not public
- sources/repos/withmartian__code-review-benchmark.md: methodology/summary.md: an offline gold-set benchmark beside an online one scored by what developers fixed after review, each checked against the other so the offline measure stays aligned with intent; unmeasured

## History
- 2026-11-16 b34: created from the Bugbot post
- 2026-11-18 b163: Sources line added from a second code-review-benchmark (withmartian) repo study

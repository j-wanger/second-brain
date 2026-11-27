---
name: Build memory only where it beats sending the raw history
aliases: [memory vs no memory, raw-history baseline]
kind: tradeoff
parent: null
theme: agent-memory
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: keep-loaded-context-small, type: contrasts, why: "shared: both weigh what history reaches the reader; differs: that one keeps every-turn context small, while here sending the whole history was often the more accurate choice while it fit"}
  - {to: "ablation-ladder", type: "supports", why: "a raw-history run may be a useful baseline for a memory system's gain where appropriate, feasible and permitted"}
---
Build agent memory only where it beats sending the raw history whole to the same reader. While history fits the window, raw history usually matches or beats memory on accuracy; memory can pay beyond the window or in cost.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: a memory product kept most of full-context accuracy at a fraction of the tokens and latency, while full context still scored highest; its gain is cost
- sources/repos/geniesinc__Memora.md: memory agents beat budget-truncated full context on long-term recall, while full context beat them on recommending

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: whether memory pays for itself against no memory) from findings already in the store; no live idea made the build-or-not decision
- 2026-11-27 evaluation closeout: relation why (to ablation-ladder) revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.

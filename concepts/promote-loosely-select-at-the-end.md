---
name: "Keep stepping stones in search; apply final requirements at acceptance"
aliases: [promotion rule versus selection rule, stepping-stone promotion, multi-objective promotion]
kind: pattern
parent: search-from-an-archive
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: cost-beside-accuracy, type: borrows_from, why: "cost is the second objective that makes the per-step rule and the final rule differ"}
---
Applied to a search with several goals, such as quality and cost: a candidate improving one goal within tolerance may be kept for exploration, while final requirements apply at acceptance; a strict final rule throughout can reject stepping stones.

## Implementations
- notes/items/arxiv-org-abs-2611-02079.md: ParetoSaddler promotes a child on quality or cost by a bootstrap gate, keeps every promoted harness as a possible parent, and applies the owner's preference once over all of them; during search it only steers parent choice

## History
- 2026-11-16 b19: created from ParetoSaddler as a child of search-from-an-archive; it adds the split between the per-step promotion rule and the final selection rule
- 2026-11-16 p: owner accepted proposal promote-loosely-select-at-the-end@f-b56; statement replaced
- 2026-11-27 p: owner accepted proposal promote-loosely-select-at-the-end@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.

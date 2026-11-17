---
name: Choose how to spend inference compute by task difficulty
aliases: [compute-optimal test-time scaling, adaptive inference strategy]
kind: tradeoff
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: cost-beside-accuracy, type: supports, why: "a strategy is judged at matched compute, so its cost must be reported beside its accuracy"}
  - {to: spend-before-the-run, type: overlaps, why: "shared: how a fixed budget is spent moves the result; differs: that idea is about not restarting a live run, this one about choosing samples, search or revision per task"}
---
The best way to spend extra inference compute (parallel samples, search against a verifier, sequential revision) depends on how hard the task is for that model. One fixed method wastes budget; estimate difficulty and choose per task.

## Implementations
- notes/items/arxiv-org-abs-2408-03314.md: Snell et al. bin MATH questions by the base model's own pass rate and pick beam search, best-of-N or revision per bin, with the pick cross-validated
- notes/items/arxiv-org-abs-2611-02566.md: a second review pass prompted to find missed bugs while keeping prior valid issues

## History
- 2026-11-16 b16: created from Snell et al. on test-time compute; no idea covered choosing a compute strategy per task
- 2026-11-16 b18: strong-plans-cheap-implements and cheap-model-until-stall (technique) attached from FrugalEvo; statement unchanged
- 2026-11-16 b43: evidence attached from CR-Bench-v2; statement unchanged

---
name: A lived-in personal config raised cost with mixed effect on success
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Adding one owner's personal config (rules, skills, hooks) cost one harness 1.67x more (costlier on 30 of 30 tasks) and lost 6.7 points; another cost 1.35x more for 0 points; a third cost 1.06x more and gained 7.8 points.

## Sources
- notes/items/harnesstax-github-io.md: harnesstax-replication, one model, 30 tasks x 3 runs; both success differences near the edge of their intervals
- sources/repos/rbartoli__harnesstax-replication.md: README.md; the replication repo itself: same model, 30 tasks x 3 runs paired by task, geometric mean of per-task ratios; MCP servers left out, so the 1.35x is a floor

## History
- 2026-11-16 b32: created from HarnessTax
- 2026-11-18 b151: Sources line from the harnesstax-replication repo study; statement unchanged

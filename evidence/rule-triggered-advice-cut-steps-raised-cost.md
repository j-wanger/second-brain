---
name: Rule-triggered advice cut steps but raised total cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Rule-triggered advice cut average steps from 47.6 to 39.8 on one benchmark yet raised average total cost from $0.27 to $0.31, and from $0.35 to $0.48 on another; the advisor itself cost $0.03 to $0.04 per instance.

## Sources
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: analysis/tables/cost_analysis.md, averages over three executors; per-model costs went both ways; advisor latency 5.8 to 39.5 s per call

## History
- 2026-11-17 b96: created from the LivePlan repo
